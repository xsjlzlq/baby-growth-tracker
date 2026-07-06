<template>
  <div class="baby-list">
    <el-page-header @back="goBack" content="我的宝宝" />
    
    <div class="list-actions">
      <el-button type="primary" @click="goToAddBaby">添加宝宝</el-button>
      <span class="baby-count">共 {{ babies.length }} 个宝宝</span>
    </div>
    
    <div v-if="loading" class="loading">
      <el-skeleton :rows="6" animated />
    </div>
    
    <div v-else-if="babies.length > 0" class="babies-container">
      <el-row :gutter="20">
        <el-col
          v-for="baby in babies"
          :key="baby.id"
          :xs="24"
          :sm="12"
          :md="8"
          :lg="6"
        >
          <el-card class="baby-card" shadow="hover" @click="goToBaby(baby.id)">
            <div class="baby-avatar">
              <el-avatar :size="80" :src="baby.avatar || defaultAvatar">
                <img :src="defaultAvatar" alt="默认头像" />
              </el-avatar>
            </div>
            <div class="baby-info">
              <h3>{{ baby.name }}</h3>
              <p class="baby-age">{{ baby.age_display }}</p>
              <p class="baby-gender">{{ baby.gender === '男' ? '👦' : '👧' }} {{ baby.gender }}</p>
              <p class="baby-birth">{{ formatDate(baby.birth_date) }}</p>
            </div>
            <div class="baby-actions" @click.stop>
              <el-button size="small" type="primary" @click="goToBaby(baby.id)">查看详情</el-button>
              <el-button size="small" @click="goToEdit(baby.id)">编辑</el-button>
            </div>
          </el-card>
        </el-col>
      </el-row>
    </div>
    
    <el-empty v-else description="还没有添加宝宝信息">
      <el-button type="primary" @click="goToAddBaby">添加第一个宝宝</el-button>
    </el-empty>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { getBabies } from '@/services/api'

const router = useRouter()

const babies = ref<any[]>([])
const loading = ref(true)

const defaultAvatar = 'https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png'

const goBack = () => {
  router.push('/dashboard')
}

const goToAddBaby = () => {
  router.push('/babies/add')
}

const goToBaby = (id: number) => {
  router.push(`/babies/${id}`)
}

const goToEdit = (id: number) => {
  router.push(`/babies/edit/${id}`)
}

const formatDate = (dateString: string) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('zh-CN')
}

const loadBabies = async () => {
  try {
    loading.value = true
    babies.value = await getBabies()
  } catch (error: any) {
    ElMessage.error('获取宝宝列表失败: ' + error.message)
    babies.value = []
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadBabies()
})
</script>

<style scoped>
.baby-list {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.list-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 20px 0;
}

.baby-count {
  color: #909399;
  font-size: 14px;
}

.loading {
  padding: 40px 0;
}

.babies-container {
  margin-top: 20px;
}

.baby-card {
  cursor: pointer;
  margin-bottom: 20px;
  transition: transform 0.2s, box-shadow 0.2s;
  text-align: center;
}

.baby-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.baby-avatar {
  margin-bottom: 15px;
}

.baby-info h3 {
  margin: 0 0 8px 0;
  font-size: 18px;
  color: #303133;
}

.baby-age {
  margin: 0 0 4px 0;
  font-size: 14px;
  color: #606266;
}

.baby-gender {
  margin: 0 0 4px 0;
  font-size: 14px;
  color: #606266;
}

.baby-birth {
  margin: 0 0 15px 0;
  font-size: 12px;
  color: #909399;
}

.baby-actions {
  display: flex;
  justify-content: center;
  gap: 8px;
}
</style>
