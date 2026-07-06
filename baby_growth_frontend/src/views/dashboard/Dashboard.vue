<template>
  <div class="dashboard">
    <el-container>
      <el-header>
        <div class="header-content">
          <h1>宝宝成长记录系统</h1>
          <div class="user-info">
            <span>欢迎，{{ user?.username }}</span>
            <el-button @click="logout" type="text">退出登录</el-button>
          </div>
        </div>
      </el-header>
      
      <el-main>
        <el-row :gutter="20">
          <el-col :span="24">
            <el-card class="welcome-card">
              <h2>欢迎使用宝宝成长记录系统</h2>
              <p>在这里记录您宝宝的成长历程，见证每一个重要时刻。</p>
              <el-button type="primary" @click="$router.push('/babies/add')">
                添加宝宝信息
              </el-button>
            </el-card>
          </el-col>
        </el-row>
        
        <el-row :gutter="20" style="margin-top: 20px;">
          <el-col :span="8">
            <el-card class="stat-card">
              <div class="stat-content">
                <h3>我的宝宝</h3>
                <p class="stat-number">{{ babies.length }}</p>
              </div>
            </el-card>
          </el-col>
          <el-col :span="8">
            <el-card class="stat-card">
              <div class="stat-content">
                <h3>成长记录</h3>
                <p class="stat-number">{{ records.length }}</p>
              </div>
            </el-card>
          </el-col>
          <el-col :span="8">
            <el-card class="stat-card">
              <div class="stat-content">
                <h3>疫苗记录</h3>
                <p class="stat-number">{{ vaccinations.length }}</p>
              </div>
            </el-card>
          </el-col>
        </el-row>
        
        <el-row :gutter="20" style="margin-top: 20px;">
          <el-col :span="12">
            <el-card>
              <template #header>
                <span>快速操作</span>
              </template>
              <div class="quick-actions">
                <el-button @click="$router.push('/records/add')" type="primary" plain>
                  添加成长记录
                </el-button>
                <el-button @click="$router.push('/vaccinations/add')" type="success" plain>
                  添加疫苗记录
                </el-button>
                <el-button @click="$router.push('/babies')" type="primary" plain>
                  查看宝宝列表
                </el-button>
                <el-button @click="$router.push('/records/list')" type="warning" plain>
                  查看成长记录
                </el-button>
              </div>
            </el-card>
          </el-col>
          <el-col :span="12">
            <el-card>
              <template #header>
                <span>最近记录</span>
              </template>
              <el-empty v-if="recentRecords.length === 0" description="暂无记录" />
              <el-timeline v-else>
                <el-timeline-item
                  v-for="record in recentRecords"
                  :key="record.id || Math.random()"
                  :timestamp="formatDate(record.record_date)"
                >
                  {{ getRecordDisplay(record) }}
                </el-timeline-item>
              </el-timeline>
            </el-card>
          </el-col>
        </el-row>
      </el-main>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { getBabies, getGrowthRecords, getVaccinations } from '@/services/api'
import { ElMessage } from 'element-plus'

const router = useRouter()
const authStore = useAuthStore()

const user = computed(() => authStore.user)
const babies = ref<any[]>([])
const records = ref<any[]>([])
const vaccinations = ref<any[]>([])
const loading = ref(false)

// 模拟最近记录
const recentRecords = computed(() => {
  return records.value.slice(0, 5)
})

const logout = () => {
  authStore.logout()
  router.push('/login')
}

const formatDate = (date: string | null | undefined) => {
  if (!date) return '未知日期'
  return new Date(date).toLocaleDateString('zh-CN')
}

const getRecordDisplay = (record: any) => {
  if (!record || typeof record !== 'object') return '暂无记录'
  
  const type = record.record_type || '未知类型'
  const value = record.value || '0'
  const unit = record.unit || ''
  
  return `${type}: ${value} ${unit}`.trim()
}

const loadDashboardData = async () => {
  loading.value = true
  try {
    const [babiesData, recordsData, vaccinationsData] = await Promise.all([
      getBabies(),
      getGrowthRecords(),
      getVaccinations()
    ])
    babies.value = babiesData
    records.value = recordsData
    vaccinations.value = vaccinationsData
  } catch (error: any) {
    ElMessage.error('加载数据失败: ' + error.message)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadDashboardData()
})
</script>

<style scoped>
.dashboard {
  min-height: 100vh;
  background-color: #f5f5f5;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 100%;
}

.header-content h1 {
  margin: 0;
  color: #303133;
  font-size: 20px;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 16px;
}

.welcome-card {
  text-align: center;
  padding: 40px 20px;
}

.welcome-card h2 {
  margin: 0 0 16px 0;
  color: #303133;
}

.welcome-card p {
  margin: 0 0 24px 0;
  color: #606266;
  font-size: 16px;
}

.stat-card {
  text-align: center;
}

.stat-content h3 {
  margin: 0 0 16px 0;
  color: #606266;
  font-size: 16px;
}

.stat-number {
  margin: 0;
  font-size: 32px;
  font-weight: bold;
  color: #409eff;
}

.quick-actions {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.quick-actions .el-button {
  width: 100%;
}
</style>