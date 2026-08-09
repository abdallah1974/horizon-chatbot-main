import requests


BASE_URL = "https://saas-rag-production.up.railway.app"


class BackendAPI:

    def __init__(self):
        self.base_url = BASE_URL

    # ----------------------------
    # Knowledge Bases
    # ----------------------------

    def get_kb(self, kb_id):

        response = requests.get(
            f"{self.base_url}/knowledge-bases/details/{kb_id}"
        )

        response.raise_for_status()

        return response.json()
    def list_kbs(self, user_id):

        response = requests.get(
            f"{self.base_url}/knowledge-bases/{user_id}"
        )

        response.raise_for_status()

        return response.json()

    def create_kb(self, data):

        response = requests.post(
            f"{self.base_url}/knowledge-bases",
            json=data
        )

        response.raise_for_status()

        return response.json()

    def update_kb(
        self,
        kb_id,
        data
    ):

        response = requests.put(
            f"{BASE_URL}/knowledge-bases/{kb_id}",
            json=data
        )

        response.raise_for_status()

        return response.json()

    def delete_kb(self, kb_id):

        response = requests.delete(
            f"{self.base_url}/knowledge-bases/{kb_id}"
        )

        response.raise_for_status()

        return response.json()

    # ----------------------------
    # Upload
    # ----------------------------
    def list_documents(
    self,
    kb_id
):

        response = requests.get(
            f"{self.base_url}/knowledge-bases/{kb_id}/documents"
        )

        response.raise_for_status()

        return response.json()

    # ----------------------------
    # Chat
    # ----------------------------

    def chat(self, data):

        response = requests.post(
            f"{BASE_URL}/chat",
            json=data
        )

        response.raise_for_status()

        return response.json()

        return response.json()
    def upload_documents(
        self,
        kb_id: str,
        user_id: str,
        files
    ):

        response = requests.post(
            f"{BASE_URL}/knowledge-bases/{kb_id}/upload",
            params={
                "user_id": user_id
            },
            files=[
                (
                    "files",
                    (
                        file.name,
                        file,
                        file.type
                    )
                )
                for file in files
            ]
        )

        response.raise_for_status()

        return response.json()
    def list_sessions(
        self,
        kb_id
    ):

        response = requests.get(
            f"{BASE_URL}/chat/sessions/{kb_id}"
        )

        response.raise_for_status()

        return response.json()


    def get_messages(
        self,
        session_id
    ):

        response = requests.get(
            f"{BASE_URL}/chat/messages/{session_id}"
        )

        response.raise_for_status()

        return response.json()
    def get_kb(
        self,
        kb_id
    ):

        response = requests.get(
            f"{BASE_URL}/knowledge-bases/details/{kb_id}"
        )

        response.raise_for_status()

        return response.json()
    
    def delete_document(self, document_id):

        response = requests.delete(
            f"{self.base_url}/documents/{document_id}"
        )

        response.raise_for_status()

        return response.json()

api = BackendAPI()