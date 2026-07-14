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
