from kedro.pipeline import Pipeline
from kedro_pyspark_demo.pipeline import create_pipeline


def register_pipelines() -> dict[str, Pipeline]:
    """Register the project's pipelines.

    Returns:
        A mapping from pipeline names to ``Pipeline`` objects.
    """
    pipeline = create_pipeline()

    return {
        "__default__": pipeline,  # usado quando chamamos session.run() sem nome
        "main": pipeline,         # você pode dar um nome explícito também
    }
