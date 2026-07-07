<template>
<div v-if="!is_logged_in">
  <h1>Admin Login</h1>
<UserLogin role="admin" @LoggedIn="is_logged_in=!is_logged_in"/>
</div>
<div v-else>
<AdminDashboard></AdminDashboard>
</div>
</template>

<script>
import UserLogin from '@/components/UserLogin.vue';
import AdminDashboard from '@/components/AdminDashboard.vue';
import { jwtDecode } from 'jwt-decode';
export default{
  name:'AdminView',
  components:{
    UserLogin,
    AdminDashboard,
  },
  data(){
    return{
      is_logged_in:false,
    }
  },
  created(){
    this.checkAdminToken()
  },
  methods:{
    checkAdminToken(){
      const token =  localStorage.getItem('access_token')
      if(token){
        const claims = jwtDecode(token)
        const role = claims.role
        if (role==='admin'){
          this.is_logged_in=true
        }
      }
    }
  }
}
</script>
