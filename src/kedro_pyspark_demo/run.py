# from kedro.framework.project import configure_project
# from kedro.framework.session import KedroSession

# if __name__ == "__main__":
#     configure_project("kedro_pyspark_demo")
#     with KedroSession.create("kedro_pyspark_demo") as session:
#         session.run()

from pathlib import Path
from kedro.framework.project import configure_project
from kedro.framework.session import KedroSession

if __name__ == "__main__":
    configure_project("kedro_pyspark_demo")

    # apontar explicitamente para /app/conf
    conf_path = Path(__file__).parent.parent / "conf"

    with KedroSession.create(
        "kedro_pyspark_demo",
        conf_source=str(conf_path)
    ) as session:
        session.run()
