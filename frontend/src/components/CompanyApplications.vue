<template>
  <div>
    <div v-if="errorMessage" class="error-box">{{ errorMessage }}</div>
    <table>
      <thead>
        <tr>
          <th>Application ID</th>
          <th>Student Name</th>
          <th>Application Date</th>
          <th>Application Status</th>
          <th>Current Feedback</th>
          <th colspan="2">Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="appl in data" :key="appl.application_id">
          <td>{{ appl.application_id }}</td>
          <td>{{ appl.student_name }}</td>
          <td>{{ appl.application_date }}</td>
          <td>{{ appl.application_status }}</td>
          <td>{{ appl.feedback }}</td>
          <td>
            <button @click="view=appl.student_id">View Student Profile</button>
            <button @click="UpdateAppl(appl.application_id, 'shortlisted', '')">Shortlist</button>
            
          </td>
          <td>
            <input type="text" placeholder="Rejection Feedback" v-model="appl.row_feedback">
            <button @click="UpdateAppl(appl.application_id, 'rejected', appl.row_feedback)">Reject with feedback</button>
          </td>
        </tr>
        <tr v-if="data.length === 0">
          <td colspan="7" style="text-align: center; color: #888; padding: 15px;">No Applications found</td>
        </tr>
      </tbody>
    </table>

    <div v-if="view">
      <CompanyViewProfile :id="view" @close="view=null"/>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import CompanyViewProfile from './CompanyViewProfile.vue';

export default {
  name: 'CompanyApplications',
  components: { CompanyViewProfile },
  data() {
    return {
      data: [],
      view: null,
      errorMessage: ''
    }
  },
  mounted() {
    this.getDrives()
  },
  methods: {
    async getDrives() {
      try {
        const token = localStorage.getItem('access_token')
        const resp = await axios.get('http://127.0.0.1:5000/api/company/get/applications', {
          headers: { Authorization: `Bearer ${token}` }
        })
        this.data = resp.data.map(item => ({
          ...item,
          row_feedback: ''
        }))
      } catch (error) {
        this.errorMessage = error.response?.data?.message || 'Failed to fetch database application list'
        console.error(error)
      }
    },
    async promptSelection(id) {
      const dateInput = prompt("Please enter the joining date (YYYY-MM-DD):");
      if (!dateInput) return;


      this.UpdateAppl(id, 'selected', dateInput);
    },
    async UpdateAppl(id, status, txtfeedback) {
      try {
        this.errorMessage = '';
        const token = localStorage.getItem('access_token');

        let payload = {};
        if (status === 'rejected') {
          payload.feedback = txtfeedback;
        } else if (status === 'selected') {
          payload.joining_date = txtfeedback;
        }

        await axios.put(`http://127.0.0.1:5000/api/company/update/application/${id}/${status}`, payload, {
          headers: { Authorization: `Bearer ${token}` }
        });

        this.getDrives();
      } catch (error) {
        this.errorMessage = error.response?.data?.message || 'Something went wrong';
        console.error(error);
      }
    }
  }
}
</script>

<style scoped>
div {
  background-color: var(--bg-surface);
  padding: 1.25rem;
  border-radius: 0.5rem;
}

table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  margin-top: 1rem;
  background-color: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 0.5rem;
  overflow: hidden;
}

th, td {
  padding: 0.85rem 1rem;
  font-size: 0.9rem;
  text-align: left;
  vertical-align: middle;
}

th {
  background-color: var(--color-secondary);
  color: var(--bg-surface);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

td {
  color: var(--text-primary);
  border-bottom: 1px solid var(--border-color);
}

tr:last-child td {
  border-bottom: none;
}

tr:hover td {
  background-color: var(--bg-dominant);
}

td button {
  display: block;
  width: 100%;
  padding: 0.45rem 0.75rem;
  font-size: 0.8rem;
  font-weight: 600;
  border-radius: 0.25rem;
  border: none;
  cursor: pointer;
  margin-bottom: 0.35rem;
  transition: opacity 0.15s ease;
}

td button:hover {
  opacity: 0.9;
}

td button:nth-of-type(1) {
  background-color: var(--bg-dominant);
  color: var(--color-secondary);
  border: 1px solid var(--color-secondary);
}

td button:nth-of-type(2) {
  background-color: #16a34a;
  color: var(--bg-surface);
}

input[type="text"] {
  width: 100%;
  padding: 0.45rem 0.65rem;
  font-size: 0.85rem;
  border: 1px solid var(--border-color);
  border-radius: 0.25rem;
  background-color: var(--bg-dominant);
  color: var(--text-primary);
  box-sizing: border-box;
  margin-bottom: 0.35rem;
}

input[type="text"]:focus {
  outline: none;
  border-color: var(--color-secondary);
  background-color: var(--bg-surface);
}

td:last-child button {
  background-color: var(--color-danger);
  color: var(--bg-surface);
  margin-bottom: 0;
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
.schedule-btn {
  background-color: var(--color-secondary, #3b82f6) !important;
  color: white !important;
}
.select-btn {
  background-color: #0284c7 !important;
  color: white !important;
}
.error-box {
  background-color: rgba(220, 38, 38, 0.08);
  border-left: 4px solid var(--color-danger, #dc2626);
  color: var(--color-danger, #dc2626);
  padding: 0.75rem 1rem;
  border-radius: 0.25rem;
  margin-bottom: 1rem;
  font-size: 0.9rem;
  font-weight: 500;
}
</style>
