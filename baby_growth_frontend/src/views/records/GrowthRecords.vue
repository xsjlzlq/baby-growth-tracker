<template>
  <div class="growth-records">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>成长记录</span>
          <el-button @click="addNewRecord" type="primary">添加记录</el-button>
        </div>
      </template>
      
      <el-table 
        :data="records" 
        style="width: 100%" 
        v-loading="loading"
        :row-class-name="tableRowClassName"
      >
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="baby.name" label="宝宝" width="120" />
        <el-table-column prop="record_type" label="类型" width="100" />
        <el-table-column prop="value" label="数值" width="100">
          <template #default="{ row }">
            {{ row.value || '-' }}
            <span v-if="row.value">{{ row.unit }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="record_date" label="记录日期" width="120">
          <template #default="{ row }">
            {{ formatDate(row.record_date) }}
          </template>
        </el-table-column>
        <el-table-column prop="notes" label="备注" />
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" @click="editRecord(row)">编辑</el-button>
            <el-button size="small" type="danger" @click="deleteRecord(row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <el-pagination
        class="pagination"
        @size-change="handleSizeChange"
        @current-change="handleCurrentChange"
        :current-page="currentPage"
        :page-sizes="[10, 20, 50, 100]"
        :page-size="pageSize"
        layout="total, sizes, prev, pager, next, jumper"
        :total="total"
        v-if="total > pageSize"
      />
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getGrowthRecords, deleteGrowthRecord } from '@/services/api'
import { getBabies } from '@/services/api'

const router = useRouter()
const records = ref<any[]>([])
const loading = ref(false)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)

const tableRowClassName = ({ rowIndex }: { rowIndex: number }) => {
  return rowIndex % 2 === 0 ? 'even-row' : 'odd-row'
}

const formatDate = (dateString: string) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('zh-CN')
}

const loadRecords = async () => {
  loading.value = true
  try {
    const response = await getGrowthRecords(
      (currentPage.value - 1) * pageSize.value,
      pageSize.value
    )
    
    // 获取所有宝宝信息以便显示宝宝姓名
    const babiesResponse = await getBabies()
    const babiesMap: Record<number, any> = {}
    babiesResponse.forEach((baby: any) => {
      babiesMap[baby.id] = baby
    })
    
    // 将宝宝信息添加到每条记录中
    records.value = response.map((record: any) => ({
      ...record,
      baby: babiesMap[record.baby_id] || { name: '未知宝宝' }
    }))
    
    // 获取总数
    // 注意：这里需要一个获取总数的API，如果后端没有提供，暂时使用假数据
    // 实际开发中，后端API应该提供获取总数的接口
    total.value = response.length > 0 ? response.length * 10 : 0 // 这里是临时方案
  } catch (error: any) {
    ElMessage.error('获取成长记录失败: ' + error.message)
  } finally {
    loading.value = false
  }
}

const addNewRecord = () => {
  router.push('/records/add')
}

const editRecord = (record: any) => {
  router.push(`/records/edit/${record.id}`)
}

const deleteRecord = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定要删除这条记录吗?', '确认删除', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await deleteGrowthRecord(id)
    ElMessage.success('删除成功')
    loadRecords()
  } catch (error) {
    console.log('取消删除')
  }
}

const handleSizeChange = (size: number) => {
  pageSize.value = size
  loadRecords()
}

const handleCurrentChange = (page: number) => {
  currentPage.value = page
  loadRecords()
}

onMounted(() => {
  loadRecords()
})
</script>

<style scoped>
.growth-records {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.pagination {
  margin-top: 20px;
  text-align: right;
}

.even-row {
  background-color: #fafafa;
}

.odd-row {
  background-color: #fff;
}
</style>