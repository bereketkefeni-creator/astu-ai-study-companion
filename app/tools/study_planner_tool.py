from app.generation.study_planner import StudyPlanner


class StudyPlannerTool:

    def __init__(self, study_planner: StudyPlanner):
        self.study_planner = study_planner

    def execute(
        self,
        topic: str,
        available_hours: float,
        retrieved_chunks: list[dict]
    ):

        if not topic.strip():
            raise ValueError("Topic cannot be empty.")

        if available_hours <= 0:
            raise ValueError("Available hours must be positive.")

        return self.study_planner.generate_plan(
            topic=topic,
            available_hours=available_hours,
            retrieved_chunks=retrieved_chunks
        )