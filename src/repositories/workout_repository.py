from sqlmodel.ext.asyncio.session import AsyncSession
from src.models.workout import Workout

class WorkoutRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, workout: Workout) -> Workout:
        self.session.add(workout)
        await self.session.commit()
        await self.session.refresh(workout)
        return workout