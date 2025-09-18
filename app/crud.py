from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from .models import Task
from .schemas import TaskCreate, TaskUpdate

async def list_tasks(db: AsyncSession):
    res = await db.execute(select(Task))
    return res.scalars().all()

async def create_task(db: AsyncSession, data: TaskCreate):
    task = Task(title=data.title)
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task

async def get_task(db: AsyncSession, task_id: int):
    res = await db.execute(select(Task).where(Task.id == task_id))
    return res.scalar_one_or_none()

async def update_task(db: AsyncSession, task_id: int, data: TaskUpdate):
    values = {k: v for k, v in data.dict(exclude_unset=True).items()}
    if not values:
        return await get_task(db, task_id)
    await db.execute(update(Task).where(Task.id == task_id).values(**values))
    await db.commit()
    return await get_task(db, task_id)

async def delete_task(db: AsyncSession, task_id: int) -> bool:
    res = await db.execute(delete(Task).where(Task.id == task_id))
    await db.commit()
    return res.rowcount > 0

