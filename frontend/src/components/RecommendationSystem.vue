<template>
  <div class="min-h-screen flex flex-col items-center justify-start bg-gray-900 text-gray-100 py-12 px-4">

    <!-- Buttons -->
    <div class="flex flex-wrap gap-4 justify-center mb-10">
      <button
        class="px-5 py-2.5 rounded-lg bg-green-600 hover:bg-green-700 transition shadow-lg"
        @click="getRecommendedMovies('user')"
      >
        Find recommended movies
      </button>
    </div>

    <!-- Dropdown row -->
    <div class="w-full max-w-3xl flex flex-wrap items-center justify-center gap-6 mb-10">

      <!-- User dropdown -->
      <div class="flex flex-col items-start">
        <label class="mb-1 text-sm">User:</label>
        <select
          id="user"
          v-model="selectedUser"
          class="bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 focus:ring-2 focus:ring-blue-500"
        >
          <option v-for="user in users" :key="user.id" :value="user.id">
            {{ user.name }}
          </option>
        </select>
      </div>

      <!-- Similarity dropdown -->
      <div class="flex flex-col items-start">
        <label class="mb-1 text-sm">Similarity algorithm:</label>
        <select
          v-model="selectedSimilarityAlgo"
          class="bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 focus:ring-2 focus:ring-blue-500"
        >
          <option value="pearson">Pearson</option>
          <option value="euclidean">Euclidean</option>
        </select>
      </div>

      <!-- Min ratings dropdown -->
      <div class="flex flex-col items-start">
        <label class="mb-1 text-sm">Min movie ratings:</label>
          <input
            type="number"
            min="1"
            v-model.number="selectedMinRatings"
            class="bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 w-24 focus:ring-2 focus:ring-blue-500"
          />
      </div>

      <!-- Show top num of movies textbox -->
      <div class="flex flex-col items-start">
        <label class="mb-1 text-sm">Show top results:</label>
        <input
          type="number"
          min="1"
          v-model.number="topResults"
          class="bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 w-24 focus:ring-2 focus:ring-blue-500"
        />
      </div>

      <!-- Results textbox -->
      <div class="flex flex-col items-start">
        <label class="mb-1 text-sm">Results:</label>
        <input
          type="text"
          v-model="resultsText"
          class="bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 w-48 focus:ring-2 focus:ring-blue-500"
          placeholder="—"
        />
      </div>
    </div>

    <!-- Table -->
    <div class="w-full max-w-3xl overflow-x-auto">
      <table class="w-full text-left border-collapse bg-gray-800 rounded-xl overflow-hidden shadow-lg">
        <thead class="bg-gray-700 text-gray-300 uppercase text-sm">
          <tr>
            <th v-for="header in tableHeaders" :key="header" class="px-4 py-3">{{ header }}</th>
          </tr>
        </thead>

        <tbody>
          <tr
            v-for="movie in tableData"
            :key="movie.id"
            class="border-b border-gray-700 hover:bg-gray-750 transition"
          >
            <td class="px-4 py-3">{{ movie.title }}</td>
            <td class="px-4 py-3">{{ movie.id }}</td>
            <td class="px-4 py-3">{{ movie.num_ratings }}</td>
            <td class="px-4 py-3">{{ movie.score }}</td>
          </tr>

          <!-- If empty -->
          <tr v-if="tableData.length === 0">
            <td colspan="4" class="text-center py-6 text-gray-400">
              No data available
            </td>
          </tr>
        </tbody>
      </table>
    </div>

  </div>
</template>

<script lang="ts" setup>
import { ref, onMounted } from "vue";
import { fetchRecommendations, fetchUsers } from "../services/api";

const users = ref<{ id: number; name: string }[]>([]);
const selectedUser = ref<number | null>(null);
const selectedSimilarityAlgo = ref<string>("euclidean");
const selectedMinRatings = ref<number>(10); // Min number of ratings is set to 10 by default
const topResults = ref<number>(5); // Show top 5 results is set to default
const resultsText = ref<string>("");
const tableHeaders = ref(["Movie", "ID", "Num ratings", "Score"]);
const tableData = ref<Array<{ title: string; id: number; num_ratings: number, score: number }>>([]);

onMounted(async () => {
  const response = await fetchUsers();

  users.value = Object.entries(response).map(([id, name]) => ({
    id: Number(id),
    name: name as string,
  }));
});

const getRecommendedMovies = async (method: "user") => {
  if (!selectedUser.value) return;

  try {
    const data = await fetchRecommendations(selectedUser.value, selectedSimilarityAlgo.value, method, selectedMinRatings.value ?? 1);

    tableHeaders.value = ["Movie", "ID", "Num ratings", "Score"];

    tableData.value = data
      .slice(0, topResults.value)
      .map((movie: any) => ({
        title: movie.movie_title,
        id: movie.movie_id,
        num_ratings: movie.num_ratings,
        score: parseFloat(movie.recommendation_score)
      }));

    resultsText.value = `${tableData.value.length} / ${data.length}`
  } catch (err) {
    console.error(err);
    resultsText.value = "Error fetching recommendations";
  }
};

</script>
