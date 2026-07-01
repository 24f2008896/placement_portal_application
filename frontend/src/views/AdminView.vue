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
      const role = localStorage.getItem('user_role')
      if (token && role === 'admin'){
        this.is_logged_in=true
      }
    }
  }
}
</script>
