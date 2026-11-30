<template>
  <div class="auth-wrap">
    <el-card class="auth-card">
      <template #header><h2 class="title">注册</h2></template>
      <el-form ref="formRef" :model="form" :rules="rules" label-position="top" @submit.prevent>
        <el-form-item label="身份" prop="role">
          <el-radio-group v-model="form.role">
            <el-radio value="coach">教练</el-radio>
            <el-radio value="player">队员</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="用户名" prop="username">
          <el-input v-model="form.username" placeholder="3-50 个字符" />
        </el-form-item>
        <el-form-item label="昵称" prop="display_name">
          <el-input v-model="form.display_name" placeholder="可选" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="form.password" type="password" show-password placeholder="至少 6 位" />
        </el-form-item>
        <el-button type="primary" class="btn" :loading="loading" @click="onSubmit">注册</el-button>
        <div class="link">
          已有账号？<router-link to="/login">返回登录</router-link>
        </div>
      </el-form>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import type { FormInstance, FormRules } from 'element-plus'
import { ElMessage } from 'element-plus'
import { useRouter } from 'vue-router'
import { register } from '@/api/auth'

const router = useRouter()
const formRef = ref<FormInstance>()
const loading = ref(false)

const form = reactive({
  role: 'player' as 'coach' | 'player',
  username: '',
  display_name: '',
  password: '',
})

const rules: FormRules = {
  role: [{ required: true, message: '请选择身份', trigger: 'change' }],
  username: [{ required: true, min: 3, max: 50, message: '用户名 3-50 个字符', trigger: 'blur' }],
  password: [{ required: true, min: 6, message: '密码至少 6 位', trigger: 'blur' }],
}

async function onSubmit() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (!valid) return
    loading.value = true
    try {
      await register({
        username: form.username,
        password: form.password,
        role: form.role,
        display_name: form.display_name || undefined,
      })
      ElMessage.success('注册成功，请登录')
      router.push('/login')
    } finally {
      loading.value = false
    }
  })
}
</script>

<style scoped>
.auth-wrap {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #0b1220, #132447);
}
.auth-card {
  width: 420px;
}
.title {
  margin: 0;
  text-align: center;
}
.btn {
  width: 100%;
}
.link {
  margin-top: 12px;
  text-align: center;
  font-size: 13px;
}
</style>
