<template>
  <div>
    <table>
      <thead>
        <tr>
        <th>Student ID</th>
        <th>Student Name</th>
        <th>Student Email</th>
        <th>Department</th>
        <th>CGPA</th>
        <th>Year Of Graduation</th>
        <th>Student status</th>
        <th>Actions</th>
        </tr>
      </thead>
      <tbody>
      <tr v-for="student in data" :key="student.student_id">
        <td> {{ student.student_id }}</td>
        <td> {{ student.student_name }}</td>
        <td>{{ student.student_email }}</td>
        <td> {{ student.department }}</td>
        <td> {{ student.cgpa }}</td>
        <td> {{ student.year_of_graduation }}</td>
        <td> {{ student.student_status }}</td>
        <td><button @click="blacklist(student.student_id)">Blacklist</button></td>
      </tr>
      </tbody>

    </table>
  </div>
</template>
<script>
import axios from 'axios';
export default{
  name:'AdminStudents',
  mounted(){
    this.get_students()
  },
  data(){
    return{
      data:[]
    }
  },
  methods:{
    async get_students(){
      const token = localStorage.getItem('access_token')
      const resp = await axios.get('http://127.0.0.1:5000/api/admin/students/get',{
        headers:{
          Authorization:`Bearer ${token}`
        }}
        )
        this.data = resp.data
    },
    async blacklist(s_id){
      const token = localStorage.getItem('access_token')
      await axios.put(`http://127.0.0.1:5000/api/admin/update/student/${s_id}`,{},{
        headers:{
          Authorization:`Bearer ${token}`
        }
      })
      this.get_students()
    }

  }
}
</script>
