<template>
<div v-if="!is_logged_in">
  <h1>Admin Login</h1>
<UserLogin role="admin" @LoggedIn="is_logged_in=!is_logged_in"/>
</div>
<div v-else>
<h1>Welcome to admin dashboard</h1>
</div>
</template>

<script>
import UserLogin from '@/components/UserLogin.vue';
export default{
  name:'AdminView',
  components:{
    UserLogin,
  },
  data(){
    return{
      is_logged_in:false,
    }
  },
  methods:{

  }
}
</script>
