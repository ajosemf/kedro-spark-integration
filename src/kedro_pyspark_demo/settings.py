from kedro_pyspark_demo.hooks import SparkHooks

HOOKS = (SparkHooks(),)

CONFIG_LOADER_ARGS = {
    "config_patterns": {
        "spark": ["base/spark.yml"]
    },
}
