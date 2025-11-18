// 全局状态
let chatHistory = [];
let isProcessing = false;

// DOM元素
const chatContainer = document.getElementById('chatContainer');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const clearBtn = document.getElementById('clearBtn');
const charCount = document.getElementById('charCount');

// 初始化
document.addEventListener('DOMContentLoaded', () => {
    messageInput.addEventListener('input', handleInput);
    messageInput.addEventListener('keydown', handleKeyDown);
    sendBtn.addEventListener('click', sendMessage);
    clearBtn.addEventListener('click', clearChat);
    
    // 自动调整输入框高度
    messageInput.addEventListener('input', autoResizeTextarea);
    
    // 聚焦输入框
    messageInput.focus();
});

// 处理输入
function handleInput() {
    const text = messageInput.value.trim();
    sendBtn.disabled = !text || isProcessing;
    updateCharCount();
}

// 更新字符计数
function updateCharCount() {
    const count = messageInput.value.length;
    charCount.textContent = `${count} / 4000`;
    if (count > 3800) {
        charCount.style.color = '#c33';
    } else {
        charCount.style.color = '#999';
    }
}

// 自动调整输入框高度
function autoResizeTextarea() {
    messageInput.style.height = 'auto';
    messageInput.style.height = Math.min(messageInput.scrollHeight, 200) + 'px';
}

// 处理键盘事件
function handleKeyDown(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        if (!sendBtn.disabled) {
            sendMessage();
        }
    }
}

// 发送消息
async function sendMessage() {
    const message = messageInput.value.trim();
    if (!message || isProcessing) return;
    
    // 添加用户消息到界面
    addMessage('user', message);
    
    // 清空输入框
    messageInput.value = '';
    messageInput.style.height = 'auto';
    handleInput();
    
    // 显示加载状态
    const loadingId = addLoadingMessage();
    isProcessing = true;
    sendBtn.disabled = true;
    
    try {
        // 发送请求
        const response = await fetch('http://localhost:15001/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
                history: chatHistory
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || '请求失败');
        }
        
        // 移除加载消息
        removeLoadingMessage(loadingId);
        
        // 添加AI回复
        addMessage('assistant', data.message);
        
        // 更新历史记录
        chatHistory = data.history || [];
        
    } catch (error) {
        removeLoadingMessage(loadingId);
        addErrorMessage(error.message);
    } finally {
        isProcessing = false;
        handleInput();
        messageInput.focus();
    }
}

// 添加消息到界面
function addMessage(role, content) {
    // 移除欢迎消息
    const welcomeMsg = chatContainer.querySelector('.welcome-message');
    if (welcomeMsg) {
        welcomeMsg.remove();
    }
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = role === 'user' ? 'U' : 'AI';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    // 格式化内容（支持Markdown基本格式）
    contentDiv.innerHTML = formatMessage(content);
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(contentDiv);
    
    chatContainer.appendChild(messageDiv);
    scrollToBottom();
}

// 格式化消息内容
function formatMessage(text) {
    // 转义HTML
    let html = text
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;');
    
    // 代码块
    html = html.replace(/```([\s\S]*?)```/g, '<pre><code>$1</code></pre>');
    
    // 行内代码
    html = html.replace(/`([^`]+)`/g, '<code>$1</code>');
    
    // 换行
    html = html.replace(/\n/g, '<br>');
    
    // 段落
    html = html.split('<br><br>').map(p => `<p>${p}</p>`).join('');
    
    return html;
}

// 添加加载消息
function addLoadingMessage() {
    const loadingId = 'loading-' + Date.now();
    
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message assistant';
    messageDiv.id = loadingId;
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = 'AI';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.innerHTML = '<div class="loading"><div class="loading-dot"></div><div class="loading-dot"></div><div class="loading-dot"></div></div>';
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(contentDiv);
    
    chatContainer.appendChild(messageDiv);
    scrollToBottom();
    
    return loadingId;
}

// 移除加载消息
function removeLoadingMessage(loadingId) {
    const loadingMsg = document.getElementById(loadingId);
    if (loadingMsg) {
        loadingMsg.remove();
    }
}

// 添加错误消息
function addErrorMessage(errorText) {
    const errorDiv = document.createElement('div');
    errorDiv.className = 'error-message';
    errorDiv.textContent = `错误: ${errorText}`;
    chatContainer.appendChild(errorDiv);
    scrollToBottom();
}

// 清空对话
function clearChat() {
    if (confirm('确定要清空所有对话吗？')) {
        chatHistory = [];
        chatContainer.innerHTML = `
            <div class="welcome-message">
                <h2>欢迎使用 AI Chat</h2>
                <p>开始对话吧！</p>
            </div>
        `;
        messageInput.focus();
    }
}

// 滚动到底部
function scrollToBottom() {
    chatContainer.scrollTop = chatContainer.scrollHeight;
}

