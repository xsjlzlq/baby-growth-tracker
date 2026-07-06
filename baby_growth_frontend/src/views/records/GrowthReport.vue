<template>
  <div class="growth-report-container">
    <el-page-header @back="goBack" content="成长报告" />
    
    <div v-if="reportData" class="report-content">
      <!-- 婴儿基本信息 -->
      <el-card class="baby-info-card">
        <template #header>
          <div class="card-header">
            <span class="info-title">{{ reportData.baby_info.name }}的信息</span>
          </div>
        </template>
        <div class="baby-info-grid">
          <div class="info-item">
            <label>性别:</label>
            <span>{{ reportData.baby_info.gender === '男' ? '👦' : '👧' }} {{ reportData.baby_info.gender }}</span>
          </div>
          <div class="info-item">
            <label>出生日期:</label>
            <span>{{ formatDate(reportData.baby_info.birth_date) }}</span>
          </div>
          <div class="info-item">
            <label>年龄:</label>
            <span>{{ reportData.baby_info.age_display }}</span>
          </div>
          <div class="info-item">
            <label>最新身高:</label>
            <span v-if="reportData.summary.latest_height">
              {{ reportData.summary.latest_height.value }}{{ reportData.summary.latest_height.unit }}
            </span>
            <span v-else>暂无数据</span>
          </div>
          <div class="info-item">
            <label>最新体重:</label>
            <span v-if="reportData.summary.latest_weight">
              {{ reportData.summary.latest_weight.value }}{{ reportData.summary.latest_weight.unit }}
            </span>
            <span v-else>暂无数据</span>
          </div>
        </div>
      </el-card>

      <!-- 数据汇总 -->
      <el-card class="summary-card">
        <template #header>
          <div class="card-header">
            <span class="info-title">数据汇总</span>
          </div>
        </template>
        <div class="summary-grid">
          <div class="summary-item">
            <div class="summary-number">{{ reportData.summary.total_records }}</div>
            <div class="summary-label">总记录数</div>
          </div>
          <div class="summary-item">
            <div class="summary-number">{{ reportData.summary.height_count }}</div>
            <div class="summary-label">身高记录</div>
          </div>
          <div class="summary-item">
            <div class="summary-number">{{ reportData.summary.weight_count }}</div>
            <div class="summary-label">体重记录</div>
          </div>
          <div class="summary-item">
            <div class="summary-number">{{ reportData.summary.milestone_count }}</div>
            <div class="summary-label">里程碑</div>
          </div>
          <div class="summary-item">
            <div class="summary-number">{{ reportData.summary.diary_count }}</div>
            <div class="summary-label">日记</div>
          </div>
        </div>
      </el-card>

      <!-- 疫苗接种统计 -->
      <el-card class="vaccination-stats-card">
        <template #header>
          <div class="card-header">
            <span class="info-title">疫苗接种统计</span>
          </div>
        </template>
        <div class="vaccination-stats">
          <div class="stats-item">
            <label>已接种:</label>
            <span>{{ reportData.vaccination_stats.total_vaccinations }}</span>
          </div>
          <div class="stats-item">
            <label>待接种:</label>
            <span>{{ reportData.vaccination_stats.upcoming_count }}</span>
          </div>
          <div class="stats-item" v-if="reportData.vaccination_stats.next_due_date">
            <label>下次接种:</label>
            <span>{{ formatDate(reportData.vaccination_stats.next_due_date) }}</span>
          </div>
        </div>
      </el-card>

      <!-- 最近里程碑 -->
      <el-card class="milestones-card" v-if="reportData.milestones && reportData.milestones.length > 0">
        <template #header>
          <div class="card-header">
            <span class="info-title">最近里程碑</span>
          </div>
        </template>
        <el-timeline>
          <el-timeline-item 
            v-for="(milestone, index) in reportData.milestones" 
            :key="index"
            :timestamp="formatDate(milestone.date)"
            placement="top"
          >
            <el-card>
              <p>{{ milestone.note }}</p>
            </el-card>
          </el-timeline-item>
        </el-timeline>
      </el-card>

      <!-- 最近日记 -->
      <el-card class="diaries-card" v-if="reportData.recent_diaries && reportData.recent_diaries.length > 0">
        <template #header>
          <div class="card-header">
            <span class="info-title">最近日记</span>
          </div>
        </template>
        <el-timeline>
          <el-timeline-item 
            v-for="(diary, index) in reportData.recent_diaries" 
            :key="index"
            :timestamp="formatDate(diary.date)"
            placement="top"
          >
            <el-card>
              <p>{{ diary.content }}</p>
            </el-card>
          </el-timeline-item>
        </el-timeline>
      </el-card>
    </div>
    
    <div v-else class="loading">
      <el-skeleton :rows="6" animated />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { getGrowthSummary } from '@/services/api'

const router = useRouter()
const route = useRoute()
const reportData = ref<any>(null)
const babyId = parseInt(route.params.babyId as string)

const goBack = () => {
  router.go(-1)
}

const formatDate = (dateString: string) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('zh-CN')
}

onMounted(async () => {
  try {
    const response = await getGrowthSummary(babyId)
    reportData.value = response
  } catch (error: any) {
    ElMessage.error('获取成长报告失败: ' + error.message)
  }
})
</script>

<style scoped>
.growth-report-container {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.report-content {
  margin-top: 20px;
}

.el-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  align-items: center;
}

.info-title {
  font-size: 18px;
  font-weight: bold;
}

.baby-info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 15px;
}

.info-item {
  display: flex;
  flex-direction: column;
}

.info-item label {
  font-weight: bold;
  margin-bottom: 5px;
  color: #606266;
}

.summary-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 20px;
}

.summary-item {
  text-align: center;
}

.summary-number {
  font-size: 24px;
  font-weight: bold;
  color: #409eff;
}

.summary-label {
  font-size: 14px;
  color: #909399;
  margin-top: 5px;
}

.vaccination-stats {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.stats-item {
  display: flex;
  justify-content: space-between;
}

.stats-item label {
  font-weight: bold;
  color: #606266;
}

.milestones-card,
.diaries-card {
  margin-top: 20px;
}

.loading {
  margin-top: 20px;
}
</style>