<template>
  <el-container style="min-height: 100vh">
    <el-header
      style="
        display: flex;
        align-items: center;
        border-bottom: 1px solid #eee;
        background-color: #fff;
      "
    >
      <div style="flex: 1; display: flex; align-items: center; font-size: 24px; font-weight: bold">
        <img style="width: 40px" ; src="@/assets/images/logo.png" alt="" />
        <div style="margin-left: 5px">智能实验室预约系统</div>
      </div>
      <div>
        <el-dropdown>
          <div style="display: flex; align-items: center; cursor: pointer">
            <img src="@/assets/images/logo.png" alt="" , style="width: 30px; border-radius: 50%" />
            <div style="margin-left: 3px">管理员</div>
          </div>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item @click="logout">退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
    </el-header>
    <el-container>
      <el-aside width="200px">
        <el-menu style="height: 100%" default-active="/manager/home">
          <el-menu-item router index="/manager/home">
            <el-icon><icon-menu /></el-icon>
            <span>系统首页</span>
          </el-menu-item>
          <el-menu-item router index="/manager/lab">
            <el-icon><House /></el-icon>
            <span>实验室管理</span>
          </el-menu-item>
          <el-menu-item router index="/manager/equ">
            <el-icon><Platform /></el-icon>
            <span>设备管理</span>
          </el-menu-item>
          <el-menu-item router index="/manager/user">
            <el-icon><User /></el-icon>
            <span>用户管理</span>
          </el-menu-item>
        </el-menu>
        Aside
      </el-aside>
      <el-main> <router-view /> </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { Document, Menu as IconMenu, House, Setting, User, Platform } from '@element-plus/icons-vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const logout = () => {
  router.push('/login')
}
</script>
