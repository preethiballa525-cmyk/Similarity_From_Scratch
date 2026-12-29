
from manual_similarity import dot_product


def calculate_similarities(user_matrix, target_user):
    """Calculate dot-product scores for all other users."""

    target_vector = user_matrix[target_user]

    similarity_scores = {}

    for user, ratings in user_matrix.items():

        if user != target_user:
            score = dot_product(target_vector, ratings)
            similarity_scores[user] = score

    return similarity_scores


def recommend_items(user_matrix, target_user, top_n=3):
    """Rank similar users and recommend unrated items."""

    scores = calculate_similarities(user_matrix, target_user)

    # Sort users by similarity score
    ranked_users = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("\nSimilarity Scores:")

    for user, score in ranked_users:
        print(user, ":", score)

    # Select top N similar users
    top_users = ranked_users[:top_n]

    print("\nTop Similar Users:")

    for user, score in top_users:
        print(user, ":", score)

    # Find recommended items
    target_ratings = user_matrix[target_user]
    recommendations = {}

    for user, score in top_users:

        if score <= 0:
            continue

        for i in range(len(target_ratings)):

            if target_ratings[i] == 0 and user_matrix[user][i] >= 4:

                recommendations[i + 1] = (
                    recommendations.get(i + 1, 0) + 1
                )

    sorted_recommendations = sorted(
        recommendations.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("\nRecommended Items:")

    if sorted_recommendations:
        for item, votes in sorted_recommendations:
            print("Item", item, "- Support:", votes)
    else:
        print("No recommendations found")


if __name__ == "__main__":

    # User-feature matrix
    users = {
        "User A": [5, 4, 0, 0, 0],
        "User B": [5, 3, 4, 0, 0],
        "User C": [0, 0, 5, 4, 0],
        "User D": [4, 4, 0, 5, 0],
        "User E": [0, 0, 4, 5, 3]
    }

    target_user = "User A"

    recommend_items(users, target_user, top_n=3)
