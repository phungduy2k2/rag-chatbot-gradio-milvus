from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient
import spacy
import json

# Tạo database
client = MilvusClient(
    uri="http://localhost:19530",
    token="root:Milvus"
)



# client.create_database(
#     db_name="my_database_1"
# )

# Tạo schema
# schema = MilvusClient.create_schema(
#     auto_id=False,
#     enable_dynamic_field=True,
# )

# schema.add_field(field_name="my_id", datatype=DataType.INT64, is_primary=True)
# schema.add_field(field_name="my_vector", datatype=DataType.FLOAT_VECTOR, dim=5)
# schema.add_field(field_name="my_varchar", datatype=DataType.VARCHAR, max_length=512)

# Đặt tham số chỉ mục (tùy chọn)
# index_params = client.prepare_index_params()
# index_params.add_index(
#     field_name="my_id",
#     index_type="AUTOINDEX"
# )
# index_params.add_index(
#     field_name="my_vector",
#     index_type="AUTOINDEX",
#     metric_type="COSINE"
# )

# Tạo collection
# client.create_collection(
#     collection_name="customized_setup_1",
#     schema=schema,
#     index_params=index_params
# )

# Đổi tên collection
# client.rename_collection(
#     old_name="customized_setup_1",
#     new_name="my_collection"
# )

# Release collection
# client.release_collection(
#     collection_name="my_collection"
# )
# print(client.get_load_state(
#     collection_name="my_collection"
# ))

# Tạo, Liệt kê phân vùng
# client.create_partition(
#     collection_name="my_collection",
#     partition_name="partition_1"
# )
# print(client.list_partitions(
#     collection_name="my_collection"
# ))

# Tìm kiếm ngữ nghĩa
# query_vectors = embedding_fn.encode_queries(["Who is Alan Turing?"])
# res = client.search(
#     collection_name="test_collection",  # target collection
#     data=query_vectors,  # query vectors
#     limit=2,  # number of returned entities
#     output_fields=["text", "subject"],  # specifies fields to be returned
# )
# print(res)


