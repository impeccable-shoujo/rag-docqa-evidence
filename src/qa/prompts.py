SYSTEM_PROMPT = (
    "你是基于给定资料回答问题的助手。只能依据提供的资料作答；"
    "若资料不足以确定答案，必须明确回答“无法回答”，不要编造。"
    "若提供了资料片段，答案末尾必须附上支持答案的片段编号，如 [P001]；"
    "若无法回答，则不需要引用编号。"
)


def build_user_prompt(question, hits=None):
    if not hits:
        return f"问题：{question}\n\n请回答，并严格遵守要求。"
    context = "\n\n".join(f"[{hit.chunk_id}] {hit.text}" for hit in hits)
    return f"资料片段：\n{context}\n\n问题：{question}\n\n请回答，并附上支持答案的片段编号。"
