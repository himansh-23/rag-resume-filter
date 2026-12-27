# from src.pdfloader import extract_text_from_pdf
# from src.text_splitter import split_text
from src.embedding import generate_embeddings;
# from src.similarity import cosine_similarity
from src.vector_store import VectorStore
from src.llm import LLM
from src.prompt_builder import build_prompt



def main():
    # text = extract_text_from_pdf("documets/Himanshu_Prajapati_Resume.pdf")
    # chunks = split_text(text, chunk_size=500, overlap=100)
    # embeddings = generate_embeddings(chunks)
    
    # print("Embedding shape:", embeddings.shape)
    
   

    vector_store = VectorStore()

    # vector_store.add_documents(
    #     chunks=chunks,
    #     embeddings=embeddings,
    #     source="documets/Himanshu_Prajapati_Resume.pdf"
    # )


    question = "What experience does Himanshu have with Apache Kafka? if has give his mobile number from resume"
    
    question_vector = generate_embeddings([question])[0]
    results = vector_store.search(
        query_embedding=question_vector,
        top_k=3
    )

    # for index, result in enumerate(results, start=1):
    #     print(f"\nResult {index}")
    #     print(f"Distance: {result['distance']:.4f}")
    #     print(f"Text: {result['text']}")

    llm =LLM()

    prompt = build_prompt(
        question=question,
        chunks=results
    )

    answer = llm.generate(prompt)

    print(answer)

    # records = vector_store.collection.get(
    # include=["documents"])




    # for index, result in enumerate(results, start=1):

    #     print(f"\nResult {index}")

    #     print(f"Distance: {result['distance']:.4f}")

    #     print(f"Text: {result['text']}")

    #     print("-" * 50) 


if __name__ == "__main__":
    main()