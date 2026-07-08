<template>
<div>

<div v-if="isLoggedIn">
  <button @click="logout">LogOut</button>
<h1>Welcome to Student's Dashboard</h1>
<div v-if="!profile">
  <h3>Student profile registration is mandatory to continue forward</h3>
  <StudentProfile @profile-completed="checkProfile"></StudentProfile>
</div>
<div v-else>
  <nav>
    <button @click="activeTab='view'">View Placement Drives</button>
    <button @click="activeTab='apply'">Applied Placement Drives</button>
  </nav>
  <main>
    <StudentDrives v-if="activeTab=='view'"></StudentDrives>
    <StudentApply v-if="activeTab=='apply'"></StudentApply>
  </main>
</div>
</div>
<div v-else-if="!isLoggedIn&&!isRegistered">
  <h1>Student Registration</h1>
  <UserRegister role="student" @registered="isRegistered=true"></UserRegister>
  <button @click="isRegistered=true" >Go to Login</button>
</div>
<div v-else>
  <h1>Student Login</h1>
  <UserLogin role="student" @LoggedIn="checkProfile"></UserLogin>
  <button @click="isRegistered=!isRegistered">Go to Register</button>
</div>
</div>
</template>

<script>
import StudentApply from '@/components/StudentApply.vue';
import StudentDrives from '@/components/StudentDrives.vue';
import StudentProfile from '@/components/StudentProfile.vue';
import UserLogin from '@/components/UserLogin.vue';
import UserRegister from '@/components/UserRegister.vue';
import { jwtDecode } from 'jwt-decode';
export default{
  name:'StudentView',
  components:{
    UserLogin,
    UserRegister,
    StudentProfile,
    StudentDrives,
    StudentApply
  },
  data(){
    return {
      isLoggedIn:false,
      isRegistered:false,
      profile:false,
      activeTab:'view',
    }
  },
  mounted(){
    this.checkProfile()
  },
  methods:{
    checkProfile(){
      const token = localStorage.getItem('access_token')
      if (token){
        const claims = jwtDecode(token)
        const role = claims.role
        if (role==='student'){
          this.isLoggedIn=true
        const prof = claims.profile
        if(prof === 'created'){
          this.profile=true
        }
        }
      }
    },
    logout(){
      localStorage.removeItem('access_token')
      this.isLoggedIn=false
    }
  }
}
</script>
