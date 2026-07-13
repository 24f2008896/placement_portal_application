<template>
  <div>
    <div v-if="errorMessage">{{ errorMessage }}</div>
      <ul>
        <li>{{ data.student_id}}</li>
        <li>{{ data.student_name }}</li>
        <li>{{ data.student_email }}</li>
        <li>{{ data.department }}</li>
        <li>{{ data.cgpa }}</li>
        <li>{{ data.yog }}</li>
        <li>{{ data.skills }}</li>
        <button @click="$emit('close')">Close</button>
      </ul>
  </div>
</template>

<script>
import axios from 'axios';

  export default{
    name:'CompanyViewProfile',
    props:{
      id:{
        type:Number,
        required:true
      }
    },
    emits:['close'],
    data(){
      return {
        data:{},
        errorMessage:''
      }
    },
    watch:{
      id:{
        immediate:true,
        handler(){
          this.getProfile()
        }
      }
    },
    mounted(){
      this.getProfile()
    },
    methods:{
      async getProfile(){
        try{
          const token = localStorage.getItem('access_token')
          const resp = await axios.get(`http://127.0.0.1:5000/api/company/view/${this.id}`,{
            headers:{
              Authorization:`Bearer ${token}`,
            }
          })
          this.data = resp.data
        }catch(error){
          this.errorMessage=error.response.data.message
          console.log(error)
        }

      }
    }
  }
</script>
