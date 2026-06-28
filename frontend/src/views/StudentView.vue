<template>
<div>
<div v-if="isLoggedIn">
<h1>Welcome to Student's Dashboard</h1>
</div>
<div v-else-if="!isLoggedIn&&!isRegistered">
  <h1>Student Registration</h1>
  <UserRegister role="student" @registered="isRegistered=!isRegistered"></UserRegister>
  <button @click="isRegistered=true">Go to Login</button>
</div>
<div v-else>
  <h1>Student Login</h1>
  <UserLogin role="student" @LoggedIn="isLoggedIn=!isLoggedIn"></UserLogin>
  <button @click="isRegistered=!isRegistered">Go to Register</button>
</div>
</div>
</template>

<script>
import UserLogin from '@/components/UserLogin.vue';
import UserRegister from '@/components/UserRegister.vue';

export default{
  name:'StudentView',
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
      if (token && role === 'student'){
        this.isLoggedIn=true
      }
    },
  }
}
</script>
