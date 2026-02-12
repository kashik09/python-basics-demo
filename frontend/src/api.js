const API_BASE = 'http://localhost:8000';

async function fetchJson(url, options = {}) {
  const response = await fetch(`${API_BASE}${url}`, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  });
  const data = await response.json();
  if (!response.ok) {
    throw new Error(data.detail || 'Request failed');
  }
  return data;
}

// Math Operations
export async function calculate(a, b, powerExp = 2, includeAdvanced = false) {
  return fetchJson('/api/calculate', {
    method: 'POST',
    body: JSON.stringify({ a, b, power_exp: powerExp, include_advanced: includeAdvanced }),
  });
}

export async function calculateAverage(numbers, precision = 2) {
  return fetchJson('/api/average', {
    method: 'POST',
    body: JSON.stringify({ numbers, precision }),
  });
}

export async function compareNumbers(a, b) {
  return fetchJson('/api/compare', {
    method: 'POST',
    body: JSON.stringify({ a, b }),
  });
}

// External APIs
export async function getJoke() {
  return fetchJson('/api/joke');
}

export async function getGithubUser(username) {
  return fetchJson(`/api/github/${username}`);
}

export async function getCountry(name) {
  return fetchJson(`/api/country/${name}`);
}

export async function getQuote() {
  return fetchJson('/api/quote');
}

// Charts
export async function getGithubStarsChart(username) {
  return fetchJson(`/api/chart/github-stars/${username}`);
}

export async function getPopulationChart() {
  return fetchJson('/api/chart/population');
}
