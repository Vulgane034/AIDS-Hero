from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def get_recommendations(prompt, validated_responses):
    """
    Recommends a response based on the user's prompt and a list of validated responses.

    Args:
        prompt (str): The user's input.
        validated_responses (list): A list of dictionaries, where each dictionary
                                     represents a validated interaction with 'prompt'
                                     and 'response' keys.

    Returns:
        str: The most similar validated response, or None if no suitable response is found.
    """
    if not validated_responses:
        return None

    prompts = [item['prompt'] for item in validated_responses]
    responses = [item['response'] for item in validated_responses]

    vectorizer = TfidfVectorizer().fit_transform([prompt] + prompts)
    vectors = vectorizer.toarray()

    prompt_vector = vectors[0]
    validated_vectors = vectors[1:]

    similarities = cosine_similarity([prompt_vector], validated_vectors)
    most_similar_index = similarities.argmax()
    similarity_score = similarities[0, most_similar_index]

    if similarity_score > 0.7:  # Set a threshold for similarity
        return responses[most_similar_index]
    else:
        return None
