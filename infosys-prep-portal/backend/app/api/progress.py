from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Problem, Topic, UserProgress, UserProblemProgress
from ..schemas.schemas import TopicProgress
from .deps import current_user

router=APIRouter(prefix='/progress', tags=['progress'])

@router.get('', response_model=list[TopicProgress])
def get_progress(db:Session=Depends(get_db), user=Depends(current_user)):
    rows=db.execute(
        select(UserProgress,Topic)
        .join(Topic,UserProgress.topic_id==Topic.id)
        .where(UserProgress.user_id==user.id)
        .order_by(Topic.name)
    ).all()
    result=[]
    for progress,topic in rows:
        recommendation='Keep practicing this topic with a mixed problem.'
        if progress.accuracy < 50:
            recommendation='Review the core concept, then try an easier problem in this topic.'
        elif progress.accuracy >= 80:
            recommendation='You are doing well; try a harder or mixed-topic problem next.'
        result.append(TopicProgress(
            topic=topic.name,attempted=progress.attempted,solved=progress.solved,
            accuracy=float(progress.accuracy),hints_used=progress.hints_used,
            time_spent_seconds=progress.time_spent_seconds,recommendation=recommendation,
        ))
    return result

@router.get('/recommendations')
def get_recommendations(db:Session=Depends(get_db), user=Depends(current_user)):
    rows=db.execute(
        select(UserProgress,Topic)
        .join(Topic,UserProgress.topic_id==Topic.id)
        .where(UserProgress.user_id==user.id)
        .order_by(UserProgress.accuracy.asc(),UserProgress.attempted.desc())
    ).all()
    recommendations=[]
    for progress,topic in rows:
        difficulty='easy' if progress.accuracy < 60 else 'medium' if progress.accuracy < 85 else 'hard'
        attempted_ids=select(UserProblemProgress.problem_id).where(UserProblemProgress.user_id==user.id)
        candidates=db.scalars(
            select(Problem).where(
                Problem.topic_id==topic.id,
                Problem.is_published.is_(True),
                Problem.difficulty==difficulty,
                Problem.id.not_in(attempted_ids),
            ).order_by(Problem.id).limit(3)
        ).all()
        recommendations.extend({'id':problem.id,'title':problem.title,'slug':problem.slug,'topic':topic.name,'difficulty':problem.difficulty,'reason':f'Practice {topic.name} based on your {progress.accuracy:.0f}% accuracy.'} for problem in candidates)
    if not recommendations:
        fresh=db.scalars(select(Problem).where(Problem.is_published.is_(True)).order_by(Problem.id).limit(5)).all()
        recommendations=[{'id':problem.id,'title':problem.title,'slug':problem.slug,'topic':problem.topic.name,'difficulty':problem.difficulty,'reason':'Start with a foundational practice problem.'} for problem in fresh]
    return recommendations