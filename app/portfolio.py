import pandas as pd
import chromadb
import uuid


class Portfolio:
    def __init__(self, file_path="app/resource/my_portfolio.csv"):
        self.file_path = file_path
        self.data = pd.read_csv(file_path)
        self.chroma_client = chromadb.PersistentClient('vectorstore')
        self.collection = self.chroma_client.get_or_create_collection(name="portfolio")

    def load_portfolio(self):
        if not self.collection.count():
            for _, row in self.data.iterrows():
                self.collection.add(documents=row["Techstack"],
                                    metadatas={"links": row["Links"]},
                                    ids=[str(uuid.uuid4())])

    # def query_links(self, skills):
    #     return self.collection.query(query_texts=skills, n_results=2).get('metadatas', [])

    def query_links(self, skills):
        # normalize to list[str]
        if skills is None:
            skills = []
        elif isinstance(skills, str):
            skills = [s.strip() for s in skills.split(",") if s.strip()]
        elif isinstance(skills, (int, float)):
            skills = [str(skills)]
        elif not isinstance(skills, (list, tuple, set)):
            skills = [str(skills)]
        else:
            skills = [str(s) for s in skills]

        if not skills:
            return []

        # best practice: query with ONE combined string
        query = " ".join(skills)

        result = self.collection.query(query_texts=[query], n_results=2)
        metas = result.get("metadatas", [])
        return metas[0] if metas else []