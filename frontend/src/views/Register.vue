<template>
  <div class="register-container">
    <div class="register-box">
      <h1 style="font-size: 24px">欢迎注册实验室预约系统</h1>
      <el-form :model="form" label-width="auto" style="max-width: 600px; margin-top: 20px">
        <el-form-item>
          <el-input
            size="large"
            v-model="form.username"
            placeholder="请输入用户名"
            prefix-icon="User"
          ></el-input>
        </el-form-item>
        <el-form-item>
          <el-input
            type="password"
            size="large"
            v-model="form.password"
            placeholder="请输入密码"
            prefix-icon="Lock"
          ></el-input>
        </el-form-item>
        <el-form-item>
          <el-input
            type="password"
            size="large"
            v-model="form.confirmPassword"
            placeholder="请确认密码"
            prefix-icon="Lock"
            show-password
          ></el-input>
        </el-form-item>
      </el-form>
      <div>
        <el-button size="default" type="primary" style="width: 100%">注册</el-button>
      </div>
      <div style="text-align: right; margin-top: 15px">
        已经有账号？请<a style="color: var(--el-color-primary)" href="/login">登陆</a>
      </div>
    </div>
  </div>
</template>

<style scoped>
.register-container {
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
}
.register-box {
  width: 380px;
  border-radius: 8px;
  box-shadow: 0 8px 12px rgba(0, 0, 0, 0.1);
  padding: 30px;
  text-align: center;
  background-color: white;
}
</style>

<script setup>
import { reactive } from 'vue'
import { User, Lock } from '@element-plus/icons-vue'
const form = reactive({
  username: '',
  password: '',
  confirmPassword: ''
})
</script>
