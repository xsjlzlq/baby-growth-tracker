module.exports = {
  devServer: {
    port: 8080,
    client: {
      overlay: {
        errors: true,
        // 屏蔽特定的运行时警告
        runtimeErrors: (error) => {
          const ignoreMessages = [
            'ResizeObserver loop completed with undelivered notifications',
            'ResizeObserver loop limit exceeded'
          ]
          // 如果错误信息在忽略列表中，返回 false 不显示覆盖层
          return !ignoreMessages.some(msg => error.message.includes(msg))
      }
    }
    },
    historyApiFallback: true
  }
}
