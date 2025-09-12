from kedro.pipeline import node, Pipeline
# from .nodes import source_node, transformation_node, sink_node
from .nodes import transformation_node

# def create_pipeline():
#     return Pipeline([
#         node(func=source_node, inputs=None, outputs="raw_data"),
#         node(func=transformation_node, inputs="raw_data", outputs="processed_data"),
#         node(func=sink_node, inputs="processed_data", outputs=None),
#     ])


def create_pipeline():
    return Pipeline([
        node(func=transformation_node, inputs="source", outputs="sink"),
    ])
