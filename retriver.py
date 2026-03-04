def get_retriever(vectorstore):
    print("********************** retriving data*********************")
    
    return vectorstore.as_retriever(
        search_type="mmr",
        search_kwargs={"k": 4}
    )