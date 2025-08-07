
# 仮の応答生成モジュール（後ほどRAGで置き換え）
def get_rag_response(user_input, stage):
    # デモ用の仮の応答
    answer = f"{stage} において『{user_input}』がある場合、FOLFOX が有効と示唆する報告があります。"
    reliability = "- 論文数：6件\n- 症例数：合計N=512\n- 試験デザイン：2件 RCT, 4件 observational"
    references = [
        "Tanaka et al. 2024, J Clin Oncol",
        "Suzuki et al. 2023, Lancet Oncol"
    ]
    return answer, reliability, references
