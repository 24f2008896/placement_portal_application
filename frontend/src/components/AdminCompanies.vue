<template>
  <div>
    <div v-if="errorMessage">{{ errorMessage }}</div>
    <input type="text" placeholder="Search by Company Name" v-model="search_query" @keyup.enter="handleSearch">
    <button @click="handleSearch">Search</button>
    <button @click="clearSearch" v-if="isSearched" style="margin-left: 5px;">Clear</button>

    <table>
      <thead>
        <tr>
          <th>Company ID</th>
          <th>Company Name</th>
          <th>Company Industry</th>
          <th>Company Location</th>
          <th>Company Email</th>
          <th>HR Contact</th>
          <th>Website</th>
          <th>Company Status</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="company in displayedCompanies" :key="company.company_id">
          <td>{{ company.company_id }}</td>
          <td>{{ company.company_name }}</td>
          <td>{{ company.company_industry }}</td>
          <td>{{ company.company_location }}</td>
          <td>{{ company.company_email }}</td>
          <td>{{ company.hr_contact }}</td>
          <td>{{ company.website }}</td>
          <td>{{ company.company_status }}</td>
          <td>
            <button @click="update(company.company_id, 'approved')" v-if="company.company_status !== 'approved'">Approve</button>
            <button v-else @click="update(company.company_id, 'rejected')">Reject</button>
            <button @click="update(company.company_id, 'blacklisted')">Blacklist</button>
          </td>
        </tr>
        <tr v-if="displayedCompanies.length === 0">
          <td colspan="7" style="text-align: center; color: #888; padding: 15px;">No companies found.</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'AdminCompany',
  mounted() {
    this.get_company();
  },
  data() {
    return {
      data: [],
      search_data: [],
      search_query: '',
      isSearched: false,
      errorMessage:''
    };
  },
  computed: {
    displayedCompanies() {
      return this.isSearched ? this.search_data : this.data;
    }
  },
  methods: {
    async get_company() {
      try {
        const token = localStorage.getItem('access_token');
        const resp = await axios.get('http://127.0.0.1:5000/api/admin/companies/get', {
          headers: {
            Authorization: `Bearer ${token}`
          }
        });
        this.data = resp.data;
      } catch (error) {
        console.log(error);
      }
    },
    async update(c_id, a) {
      try {
        const token = localStorage.getItem('access_token');
        await axios.put(`http://127.0.0.1:5000/api/admin/update/company/${c_id}/${a}`, {}, {
          headers: {
            Authorization: `Bearer ${token}`
          }
        });
        this.get_company()
      } catch (error) {
        this.errorMessage = error.response?.data?.message
        console.log(error);
      }
    },
    async handleSearch() {

      if (!this.search_query.trim()) {
        this.clearSearch();
        return;
      }

      try {
        const token = localStorage.getItem('access_token');

        const resp = await axios.get(`http://127.0.0.1:5000/api/admin/search/company/${this.search_query}`, {
          headers: {
            Authorization: `Bearer ${token}`
          }
        });
        this.search_data = resp.data;
        this.isSearched = true;
      } catch (error) {
        this.errorMessage = error.response?.data?.message
        console.log(error);
      }
    },
    clearSearch() {
      this.search_query = '';
      this.search_data = [];
      this.isSearched = false;
      this.get_company();
    }
  }
};
</script>

<style scoped>
/* 60% Dominant: Content Canvas and Inputs */
div {
  background-color: var(--bg-surface);
  padding: 1rem;
  border-radius: 0.5rem;
}

input[type="text"] {
  padding: 0.5rem 0.75rem;
  font-size: 0.9rem;
  border: 1px solid var(--border-color);
  border-radius: 0.375rem;
  background-color: var(--bg-dominant);
  color: var(--text-primary);
  min-width: 260px;
  margin-right: 0.5rem;
}

input[type="text"]:focus {
  outline: none;
  border-color: var(--color-secondary);
  background-color: var(--bg-surface);
}

table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  margin-top: 1.25rem;
  background-color: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 0.375rem;
  overflow: hidden;
}

td {
  padding: 0.75rem 1rem;
  color: var(--text-primary);
  border-bottom: 1px solid var(--border-color);
  font-size: 0.85rem;
  vertical-align: middle;
}

tr:last-child td {
  border-bottom: none;
}

tr:hover td {
  background-color: var(--bg-dominant);
}

/* 30% Secondary: Headers and Structural Identification */
th {
  background-color: var(--color-secondary);
  color: var(--bg-surface);
  font-weight: 600;
  text-align: left;
  padding: 0.85rem 1rem;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* 10% Accent: Action Controls and Alerts */
button {
  padding: 0.5rem 1rem;
  font-size: 0.85rem;
  font-weight: 600;
  border-radius: 0.375rem;
  border: none;
  cursor: pointer;
  background-color: var(--color-accent);
  color: var(--bg-surface);
  transition: background-color 0.15s ease;
}

button:hover {
  background-color: var(--color-accent-hover);
}

button:nth-of-type(2) {
  background-color: transparent;
  color: var(--text-muted);
  border: 1px solid var(--border-color);
}

button:nth-of-type(2):hover {
  background-color: var(--bg-dominant);
  color: var(--text-primary);
}

td button {
  padding: 0.4rem 0.75rem;
  font-size: 0.8rem;
  margin-right: 0.35rem;
}

td button:nth-of-type(1) {
  background-color: #16a34a; /* Direct Approve Accent */
}

td button:nth-of-type(1):hover {
  background-color: #15803d;
}

td button:has(+ button),
td button:last-child {
  background-color: var(--color-danger); /* Reject / Blacklist Accent */
}

td button:has(+ button):hover,
td button:last-child:hover {
  background-color: var(--color-danger-hover);
}

div[v-if="errorMessage"] {
  background-color: rgba(220, 38, 38, 0.08);
  border-left: 4px solid var(--color-danger);
  color: var(--color-danger);
  padding: 0.75rem 1rem;
  border-radius: 0.25rem;
  margin-bottom: 1rem;
  font-size: 0.9rem;
  font-weight: 500;
}
</style>
