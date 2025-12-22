export async function fetchRecommendations(userId: number, algorithm: string, method: string, minRatings: number) {
  const query = new URLSearchParams({
    user_id: userId.toString(),
    algorithm,
    method,
    min_ratings: minRatings.toString()
  });

  const res = await fetch(`http://localhost:5000/api/v1/recommendations?${query}`);
  return res.json();
}

export async function fetchUsers() {
  const res = await fetch('http://localhost:5000/api/v1/users');
  return res.json();
};