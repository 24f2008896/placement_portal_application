<template>
<div>

<div v-if="isLoggedIn">
  <button @click="logout">LogOut</button>
<h1>Welcome to Company's Dashboard</h1>
<div v-if="profile==='not_created'">
  <h3>Company profile registration is mandatory to continue forward</h3>
  <CompanyProfile @profile-completed="checkProfile"></CompanyProfile>
</div>
<div v-else-if="profile==='created'">
<h2>Wait for Admin's Approval to continue to your dashboard</h2>
</div>
<div v-else-if="profile==='blacklisted'">
  <h2>Your account has been blacklisted. Contact Admin -> admin@gmail.com</h2>
</div>
<div v-else-if="profile==='rejected'">
  <h2>Your account has been rejected</h2>
</div>
<div v-else>
<nav>
  <button @click="activeTab='drives'">Placement Drives</button>
  <button @click="activeTab='applications'">View Applications</button>
  <button @click="activeTab='interviews'">Do Interviews</button>
</nav>
<main>
  <CompanyApplications v-if="activeTab=='applications'"></CompanyApplications>
  <CompanyDrives v-if="activeTab=='drives'"></CompanyDrives>
  <CompanyInterviews v-if="activeTab=='interviews'"></CompanyInterviews>
</main>
</div>
</div>
<div v-else-if="!isLoggedIn&&!isRegistered">
  <h1>Company Registration</h1>
  <UserRegister role="company" @registered="isRegistered=true"></UserRegister>
  <button @click="isRegistered=true" >Go to Login</button>
</div>
<div v-else>
  <h1>Company Login</h1>
  <UserLogin role="company" @LoggedIn="checkProfile"></UserLogin>
  <button @click="isRegistered=!isRegistered">Go to Register</button>
</div>
</div>
</template>

<script>
import CompanyApplications from '@/components/CompanyApplications.vue';
import CompanyDrives from '@/components/CompanyDrives.vue';
import CompanyInterviews from '@/components/CompanyInterviews.vue';
import CompanyProfile from '@/components/CompanyProfile.vue';
import UserLogin from '@/components/UserLogin.vue';
import UserRegister from '@/components/UserRegister.vue';
import { jwtDecode } from 'jwt-decode';

export default{
  name:'CompanyView',
  components:{
    UserLogin,
    UserRegister,
    CompanyProfile,
    CompanyApplications,
    CompanyDrives,
    CompanyInterviews
  },
  data(){
    return {
      isLoggedIn:false,
      isRegistered:false,
      profile:false,
      activeTab:'applications'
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
        if (role==='company'){
          this.isLoggedIn=true
        }
      }
      if (token){
        const claims = jwtDecode(token)
        const prof = claims.profile
        this.profile=prof
      }
    },
    logout(){
      localStorage.removeItem('access_token')
      this.isLoggedIn=false
    }
  }
}
</script>
