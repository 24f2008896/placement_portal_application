<template>
  <div>
    <h2>Placement Statistics</h2>
    <div v-if="exmsg">{{ exmsg }}</div>
    <p>Active Students on the platform: {{ summary.active_students }}</p>
    <p>Active Companies : {{ summary.active_companies }}</p>
    <p>Approved Drives: {{ summary.active_drives }}</p>
    <p>Total Placements : {{ summary.total_placements }}</p>
    <div v-if="summary.company_names">
      <Bar :data="countChartData" :options="{responsive:true}"></Bar>
    </div>

  </div>
</template>

<script>
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  BarElement,
  CategoryScale,
  LinearScale
} from 'chart.js'
import { Bar } from 'vue-chartjs'
import axios from 'axios'

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend)
export default{
  name:'AdminReports',
  components: {
    Bar
  },
  data() {
    return {
      summary:{},
      exmsg: null
    }
  },
  computed:{
    countChartData(){
      return{
        labels: this.summary.company_names || [],
        datasets:[
          {
            label:'Applications',
            data:this.summary.company_applications || [],
            backgroundColor:'blue'
          },
          {
            label:'Placements',
            data:this.summary.company_placements || [],
            backgroundColor:'green'
          }
        ]
      }
    }
  },
  mounted(){
    this.fetchSummary()
  },
  methods:{
    async fetchSummary(){
      try{
        const token = localStorage.getItem('access_token')
        const resp = await axios.get('http://127.0.0.1:5000/api/admin/summary',{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.summary = resp.data
      }catch(error){
        this.exmsg = error.response?.data?.message
        console.log(error)
      }
    },
  }


}
</script>

<style scoped>
div {
  background-color: var(--bg-surface);
  padding: 2rem;
  border-radius: 0.5rem;
}
h2 {
  color: var(--color-secondary);
  font-size: 1.75rem;
  font-weight: 700;
  margin-bottom: 1.5rem;
  border-left: 5px solid var(--color-secondary);
  padding-left: 0.75rem;
}
p {
  color: var(--text-muted);
  font-size: 1.05rem;
  line-height: 1.6;
  margin: 0.75rem 0;
  padding: 0.75rem 0;
  border-bottom: 1px solid var(--border-color);
  display: flex;
  justify-content: space-between;
}
div[v-if="summary.company_names"] {
  margin-top: 2rem;
  padding: 1.5rem;
  background-color: var(--bg-dominant);
  border-radius: 0.5rem;
  border: 1px solid var(--border-color);
}
div[v-if="exmsg"] {
  background-color: rgba(220, 38, 38, 0.08);
  border-left: 4px solid var(--color-danger);
  color: var(--color-danger);
  padding: 1rem;
  border-radius: 0.375rem;
  margin-bottom: 1.5rem;
  font-weight: 500;
}
</style>
