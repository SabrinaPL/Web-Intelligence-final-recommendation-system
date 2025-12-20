export async function fetchSimilarity(userId: number, algorithm: string) {
  const query = new URLSearchParams({
    user_id: userId.toString(),
    algorithm,
  });

  const res = await fetch(`http://localhost:5000/api/v1/similarity?${query}`);
  return res.json();
}

export async function fetchRecommendations(userId: number, algorithm: string, method: string) {
  const query = new URLSearchParams({
    user_id: userId.toString(),
    algorithm,
    method
  });

  const res = await fetch(`http://localhost:5000/api/v1/recommendations?${query}`);
  return res.json();
}

export async function fetchUsers() {
  const res = await fetch('http://localhost:5000/api/v1/users');
  return res.json();
};