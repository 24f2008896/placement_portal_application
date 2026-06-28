<template>
<div>
<div v-if="isLoggedIn">
<h1>Welcome to Company's Dashboard</h1>
</div>
<div v-else-if="!isLoggedIn&&!isRegistered">
  <h1>Company Registration</h1>
  <UserRegister role="company" @registered="isRegistered=!isRegistered"></UserRegister>
  <button @click="isRegistered=true">Go to Login</button>
</div>
<div v-else>
  <h1>Company Login</h1>
  <UserLogin role="company" @LoggedIn="isLoggedIn=!isLoggedIn"></UserLogin>
  <button @click="isRegistered=!isRegistered">Go to Register</button>
</div>
</div>
</template>

<script>
import UserLogin from '@/components/UserLogin.vue';
import UserRegister from '@/components/UserRegister.vue';

export default{
  name:'CompanyView',
  components:{
    UserLogin,
    UserRegister
  },
  data(){
    return {
      isLoggedIn:false,
      isRegistered:false
    }
  },
  created(){
    this.checkLogin()
  },
  methods:{
    checkLogin(){
      const token = localStorage.getItem('access_token')
      const role = localStorage.getItem('user_role')
      if (token && role === 'company'){
        this.isLoggedIn=true
      }
    },
  }
}
</script>
