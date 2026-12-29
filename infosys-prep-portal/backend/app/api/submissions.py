from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Problem, TestCase, Submission, UserProgress, UserProblemProgress
from ..schemas.schemas import RunRequest, RunResponse, SubmitRequest, SubmissionResponse
from ..services.executor_client import execute_submission
from .deps import current_user

router=APIRouter(prefix='/submissions', tags=['submissions'])

@router.post('/run', response_model=RunResponse)
def run_code(req:RunRequest, db:Session=Depends(get_db), user=Depends(current_user)):
    problem=db.get(Problem,req.problem_id)
    if not problem or not problem.is_published:
        raise HTTPException(404,'Problem not found')
    visible_cases=db.scalars(
        select(TestCase).where(
            TestCase.problem_id==problem.id,
            TestCase.is_hidden.is_(False),
        ).order_by(TestCase.id)
    ).all()
    if not visible_cases:
        raise HTTPException(400,'Problem has no visible test cases')

    result=execute_submission(
        req.language, req.source_code, visible_cases,
        problem.time_limit_ms, problem.memory_limit_mb,
    )
    status=result.get('status','system_error')
    if status not in {'accepted','wrong_answer','compile_error','runtime_error','timeout','system_error'}:
        status='system_error'
    passed=min(max(int(result.get('passed_count',0)),0),len(visible_cases))
    message=(
        'The execution service is unavailable. Your code was not run.'
        if status=='system_error'
        else f'Passed {passed} of {len(visible_cases)} visible test cases.'
    )
    return RunResponse(
        status=status,
        total_visible=len(visible_cases),
        passed_visible=passed,
        message=message,
        execution_ms=result.get('execution_ms'),
        memory_kb=result.get('memory_kb'),
    )

@router.post('', response_model=SubmissionResponse)
def submit(req:SubmitRequest, db:Session=Depends(get_db), user=Depends(current_user)):
    problem=db.get(Problem,req.problem_id)
    if not problem or not problem.is_published:
        raise HTTPException(404,'Problem not found')
    cases=db.scalars(select(TestCase).where(TestCase.problem_id==problem.id)).all()
    if not cases:
        raise HTTPException(400,'Problem has no test cases')

    progress=db.scalar(select(UserProblemProgress).where(UserProblemProgress.user_id==user.id,UserProblemProgress.problem_id==problem.id))
    verified_hints_used=progress.hints_used if progress else 0
    hidden_cases=[case for case in cases if case.is_hidden]
    submission=Submission(
        user_id=user.id,problem_id=problem.id,language=req.language,source_code=req.source_code,
        total_count=len(cases),hidden_total=len(hidden_cases),status='running',
        hints_used=verified_hints_used,time_taken_seconds=req.time_taken_seconds,
    )
    db.add(submission)
    db.flush()
    result=execute_submission(
        req.language, req.source_code, cases,
        problem.time_limit_ms, problem.memory_limit_mb,
    )
    submission.passed_count=min(max(int(result.get('passed_count',0)),0),len(cases))
    submission.status=result.get('status','system_error')
    if submission.status not in {'accepted','wrong_answer','compile_error','runtime_error','timeout','system_error'}:
        submission.status='system_error'
    reported_hidden_passed=result.get('hidden_passed')
    submission.hidden_passed=(
        len(hidden_cases) if submission.status=='accepted'
        else min(max(int(reported_hidden_passed or 0),0),len(hidden_cases))
    )
    submission.failure_category=_failure_category(submission.status,result.get('failure_category'))
    submission.execution_ms=result.get('execution_ms')
    submission.memory_kb=result.get('memory_kb')

    if progress is None:
        progress=UserProblemProgress(user_id=user.id,problem_id=problem.id,attempts=0,solved=False,hints_used=0,time_spent_seconds=0)
        db.add(progress)
    was_solved=progress.solved
    progress.attempts+=1
    progress.solved=progress.solved or submission.status=='accepted'
    progress.time_spent_seconds+=req.time_taken_seconds

    topic_progress=db.scalar(select(UserProgress).where(UserProgress.user_id==user.id,UserProgress.topic_id==problem.topic_id))
    if topic_progress is None:
        topic_progress=UserProgress(user_id=user.id,topic_id=problem.topic_id,attempted=0,solved=0,accuracy=0,hints_used=0,time_spent_seconds=0)
        db.add(topic_progress)
    topic_progress.attempted+=1
    topic_progress.solved+=1 if submission.status=='accepted' and not was_solved else 0
    topic_progress.accuracy=round(topic_progress.solved/topic_progress.attempted*100,2)
    topic_progress.hints_used+=verified_hints_used
    topic_progress.time_spent_seconds+=req.time_taken_seconds

    db.commit()
    return SubmissionResponse(
        submission_id=submission.id,status=submission.status,total_hidden=submission.hidden_total,
        passed_hidden=submission.hidden_passed,failure_category=submission.failure_category,
        message=_safe_message(submission.status,submission.failure_category,submission.hidden_passed,submission.hidden_total),
        execution_ms=submission.execution_ms,memory_kb=submission.memory_kb,
    )

def _failure_category(status: str, reported: str | None) -> str | None:
    allowed={'Wrong Answer','Time Limit Exceeded','Memory Limit Exceeded','Compilation Error','Runtime Error','Invalid Input Handling','Edge Case Failure','Constraint/Complexity Failure'}
    if reported in allowed:
        return reported
    return {
        'accepted':None,'wrong_answer':'Wrong Answer','timeout':'Time Limit Exceeded',
        'memory_limit':'Memory Limit Exceeded','compile_error':'Compilation Error',
        'runtime_error':'Runtime Error','invalid_input':'Invalid Input Handling','system_error':None,
    }.get(status,'Runtime Error')

def _safe_message(status: str, category: str | None, passed: int, total: int) -> str:
    if status=='system_error':
        return 'The execution service is unavailable. Your code was saved but not evaluated.'
    if status=='accepted':
        return 'All hidden tests passed.'
    if category=='Wrong Answer' and passed==0:
        return 'Your output did not match expected results. Review the problem format and edge cases.'
    if category=='Wrong Answer':
        return 'Your solution passed some cases but failed boundary or duplicate-value cases. Recheck those conditions.'
    return f'{category or "Submission failed"}. Review the constraints and your handling of boundary cases.'