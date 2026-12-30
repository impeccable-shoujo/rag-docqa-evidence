from dataclasses import dataclass, field


@dataclass(frozen=True)
class CorpusChunk:
    id: str
    title: str
    text: str


@dataclass(frozen=True)
class Question:
    id: str
    question: str
    answer: str
    is_impossible: bool
    title: str
    gold_ids: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class RetrievalHit:
    chunk_id: str
    score: float
    text: str


@dataclass(frozen=True)
class QAResult:
    question_id: str
    scheme: str
    answer: str
    cited_ids: list[str]
    is_refusal: bool
    latency_ms: float
    prompt_tokens: int
    completion_tokens: int
    cost: float


SCHEMES = ("A_direct", "B_bm25", "C_vector")
