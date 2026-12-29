from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from ..db import get_db
from ..models import Problem, Hint, TestCase, Topic, Round, Level, UserProblemProgress, Language, InterviewQuestion
from ..schemas.schemas import ProblemSummary, ProblemDetail, VisibleTestCase, ProblemHint, ProblemSolution, InterviewQuestionSummary
from .deps import current_user

router=APIRouter(prefix='/problems', tags=['problems'])

@router.get('/catalog/rounds')
def get_round_catalog(db:Session=Depends(get_db), user=Depends(current_user)):
    rounds=db.scalars(select(Round).order_by(Round.sequence)).all()
    payload=[]
    for round_row in rounds:
        levels=db.scalars(select(Level).where(Level.round_id==round_row.id).order_by(Level.sequence)).all()
        topics=db.scalars(select(Topic).where(Topic.round_id==round_row.id).order_by(Topic.name)).all()
        payload.append({'slug':round_row.slug,'name':round_row.name,'levels':[{'slug':level.slug,'name':level.name} for level in levels],'topics':[{'name':item.name,'level_id':item.level_id} for item in topics]})
    languages=db.scalars(select(Language).where(Language.enabled.is_(True)).order_by(Language.id)).all()
    return {'rounds':payload,'languages':[{'slug':item.slug,'name':item.display_name} for item in languages]}

@router.get('/interview/questions', response_model=list[InterviewQuestionSummary])
def list_interview_questions(
    round: str | None = Query(default=None, pattern='^(technical|project|hr|managerial)$'),
    category: str | None = None,
    limit: int = Query(default=100, ge=1, le=200),
    db: Session = Depends(get_db),
    user=Depends(current_user),
):
    query=select(InterviewQuestion)
    if round:
        query=query.where(InterviewQuestion.round==round)
    if category:
        query=query.where(InterviewQuestion.category==category)
    rows=db.scalars(query.order_by(InterviewQuestion.id).limit(limit)).all()
    return [InterviewQuestionSummary(id=item.id,round=item.round,category=item.category,question=item.question,ideal_answer=item.ideal_answer,difficulty=item.difficulty) for item in rows]

@router.get('', response_model=list[ProblemSummary])
def list_problems(
    round_slug: str | None = None,
    level_slug: str | None = None,
    track: str | None = None,
    topic: str | None = None,
    difficulty: str | None = None,
    pattern: str | None = None,
    db: Session = Depends(get_db),
    user=Depends(current_user),
):
    query=select(Problem,Topic,Round,Level).join(Topic,Problem.topic_id==Topic.id).outerjoin(Round,Problem.round_id==Round.id).outerjoin(Level,Problem.level_id==Level.id).where(
        Problem.is_published.is_(True),
        ~Problem.slug.like('company-%'),
    )
    if round_slug:
        query=query.where(Round.slug==round_slug)
    if track:
        track_lower = track.lower().strip()
        if track_lower in {'se', 'infosys-se', 'infosys_se'}:
            query=query.where(Level.slug.in_(['beginner', 'easy']))
        elif track_lower in {'dse', 'infosys-dse', 'infosys_dse'}:
            query=query.where(Level.slug=='intermediate')
        elif track_lower in {'sp', 'infosys-sp', 'infosys_sp'}:
            query=query.where(Level.slug=='advanced')
    if level_slug:
        if ',' in level_slug:
            query=query.where(Level.slug.in_([s.strip() for s in level_slug.split(',')]))
        else:
            query=query.where(Level.slug==level_slug)
    if topic:
        query=query.where(Topic.name==topic)
    if pattern:
        query=query.where(Problem.pattern==pattern)
    if difficulty:
        if difficulty not in {'easy','medium','hard','advanced'}:
            raise HTTPException(422,'difficulty must be easy, medium, hard, or advanced')
        query=query.where(Problem.difficulty==difficulty)
    rows=db.execute(query.order_by(Problem.id)).all()

    progress_map = {}
    if user:
        progress_rows = db.scalars(select(UserProblemProgress).where(UserProblemProgress.user_id == user.id)).all()
        progress_map = {row.problem_id: row for row in progress_rows}

    return [
        ProblemSummary(
            id=p.id,
            title=p.title,
            slug=p.slug,
            difficulty=p.difficulty,
            topic=t.name,
            round=r.slug if r else None,
            level=l.slug if l else None,
            pattern=p.pattern,
            is_solved=bool(progress_map[p.id].solved) if p.id in progress_map else False,
            attempts=progress_map[p.id].attempts if p.id in progress_map else 0,
        )
        for p,t,r,l in rows
    ]

@router.get('/{problem_id}', response_model=ProblemDetail)
def get_problem(problem_id:int, language: str='python', db:Session=Depends(get_db), user=Depends(current_user)):
    p=db.get(Problem,problem_id)
    if not p or not p.is_published: raise HTTPException(404,'Problem not found')
    if language not in {'python','java','cpp','javascript','c'}:
        raise HTTPException(422,'Unsupported language')
    topic=db.get(Topic,p.topic_id)
    round_row=db.get(Round,p.round_id) if p.round_id else None
    level_row=db.get(Level,p.level_id) if p.level_id else None
    hint_count=db.scalar(select(func.count(Hint.id)).where(Hint.problem_id==p.id)) or 0
    visible_cases=db.scalars(select(TestCase).where(TestCase.problem_id==p.id,TestCase.is_hidden.is_(False)).order_by(TestCase.id)).all()
    starter=getattr(p,f'starter_{language}',None)
    user_prog=db.scalar(select(UserProblemProgress).where(UserProblemProgress.user_id==user.id,UserProblemProgress.problem_id==p.id)) if user else None
    return ProblemDetail(
        id=p.id,title=p.title,slug=p.slug,difficulty=p.difficulty,topic=topic.name,
        round=round_row.slug if round_row else None,level=level_row.slug if level_row else None,pattern=p.pattern,
        is_solved=bool(user_prog.solved) if user_prog else False,
        attempts=user_prog.attempts if user_prog else 0,
        statement=p.statement,input_format=p.input_format,output_format=p.output_format,constraints_text=p.constraints_text,
        starter_code=starter,sample_input=p.sample_input,sample_output=p.sample_output,
        core_concept=p.core_concept,common_mistake=p.common_mistake,edge_cases=p.edge_cases,
        expected_approach=p.expected_approach,brute_force_approach=p.brute_force_approach,
        optimized_approach=p.optimized_approach,constraints_rationale=p.constraints_rationale,
        time_complexity=p.time_complexity,space_complexity=p.space_complexity,
        time_limit_ms=p.time_limit_ms,memory_limit_mb=p.memory_limit_mb,hint_count=hint_count,
        visible_test_cases=[VisibleTestCase(input=c.input_data,expected_output=c.expected_output) for c in visible_cases],
    )

@router.get('/{problem_id}/hints/{level}', response_model=ProblemHint)
def get_hint(problem_id:int, level:int, db:Session=Depends(get_db), user=Depends(current_user)):
    if level not in {1,2,3}:
        raise HTTPException(404,'Hint not found')
    problem=db.get(Problem,problem_id)
    if not problem or not problem.is_published:
        raise HTTPException(404,'Problem not found')
    progress=db.scalar(select(UserProblemProgress).where(UserProblemProgress.user_id==user.id,UserProblemProgress.problem_id==problem_id))
    if level > (progress.hints_used if progress else 0) + 1:
        raise HTTPException(409,'Unlock the previous hint first')
    hint=db.scalar(select(Hint).where(Hint.problem_id==problem_id,Hint.level==level))
    if not hint:
        raise HTTPException(404,'Hint not found')
    if not progress:
        progress=UserProblemProgress(user_id=user.id,problem_id=problem_id,hints_used=level)
        db.add(progress)
    else:
        progress.hints_used=max(progress.hints_used,level)
    db.commit()
    return ProblemHint(level=level,text=hint.hint_text)

@router.get('/{problem_id}/solution', response_model=ProblemSolution)
def get_solution(problem_id:int, language:str='python', db:Session=Depends(get_db), user=Depends(current_user)):
    if language not in {'python','java','cpp','javascript'}:
        raise HTTPException(422,'Unsupported language')
    problem=db.get(Problem,problem_id)
    if not problem or not problem.is_published:
        raise HTTPException(404,'Problem not found')
    progress=db.scalar(select(UserProblemProgress).where(UserProblemProgress.user_id==user.id,UserProblemProgress.problem_id==problem_id))
    if not progress or not progress.solved:
        raise HTTPException(403,'Solve the problem before viewing its solution')
    solution=getattr(problem,f'solution_{language}',None)
    if not solution:
        raise HTTPException(404,'Solution is not available for this language')
    return ProblemSolution(
        explanation=problem.explanation,core_concept=problem.core_concept,
        expected_approach=problem.expected_approach,brute_force_approach=problem.brute_force_approach,
        optimized_approach=problem.optimized_approach,time_complexity=problem.time_complexity,
        space_complexity=problem.space_complexity,solution=solution,
    )
