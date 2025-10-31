
def extract_from_identity(self, identity_url: str, schema=IDENTITY_SCHEMA) -> list:
    # Extract al information from the document url
    id_content_from_url = self.form_recognizer_client.begin_recognize_identity_documents_from_url(
        identity_url)

    id_content = id_content_from_url.result()

    # Transform it into a dict
    return [recognized_form_to_dict(result.fields, schema) for result in id_content]

def extract_from_identity_file(self, indentity_file, schema=IDENTITY_SCHEMA) -> list:
    # Extract al information from the document file
    id_content_from_file = self.form_recognizer_client.begin_recognize_identity_documents(
        indentity_file)

    id_content = id_content_from_file.result()

    # Transform it into a dict
    return [recognized_form_to_dict(result.fields, schema) for result in id_content]