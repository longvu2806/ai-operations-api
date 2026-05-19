// ==================== QUẢN LÝ TRẠNG THÁI HỆ THỐNG ====================
const initializedModules = {
    chatbot: false,
    predictor: false
};

// ==================== ROUTER ĐIỀU PHỐI TAB (AJAX + CACHING) ====================
async function switchTab(tabId, event) {
    if (event) event.preventDefault();

    const views = ['home', 'chatbot', 'predictor'];
    
    // Ẩn tất cả các phân hệ hiện tại
    views.forEach(id => {
        const el = document.getElementById('view-' + id);
        if (el) el.style.display = 'none';
    });

    const targetContainer = document.getElementById('view-' + tabId);
    if (!targetContainer) return;

    // Nếu phân hệ trống, tiến hành nạp động qua HTTP Fetch
    if (targetContainer.innerHTML.trim() === "") {
        targetContainer.innerHTML = `
            <div class="flex items-center justify-center h-full w-full bg-surface py-20">
                <div class="text-lg font-medium text-on-surface-variant animate-pulse flex items-center gap-2">
                    <span class="material-symbols-outlined animate-spin">sync</span> Đang kết nối phân hệ dữ liệu...
                </div>
            </div>`;
        
        try {
            const fileName = tabId === 'chatbot' ? 'aichatbot.html' : 'predict.html';
            const response = await fetch(fileName);
            
            if (!response.ok) throw new Error(`Không thể nạp tệp cấu phần: ${fileName}`);
            
            const htmlText = await response.text();
            
            const parser = new DOMParser();
            const doc = parser.parseFromString(htmlText, 'text/html');
            const mainContent = doc.querySelector('main');
            
            if (mainContent) {
                targetContainer.innerHTML = mainContent.innerHTML;
            } else {
                targetContainer.innerHTML = doc.body.innerHTML;
            }

            // Đăng ký sự kiện (Event Binding) cho từng phân hệ sau khi dựng xong DOM
            if (tabId === 'chatbot' && !initializedModules.chatbot) {
                initChatbotLogic(targetContainer);
                initializedModules.chatbot = true;
            } else if (tabId === 'predictor' && !initializedModules.predictor) {
                initPredictorLogic(targetContainer);
                initializedModules.predictor = true;
            }

        } catch (error) {
            targetContainer.innerHTML = `
                <div class="flex items-center justify-center h-full w-full text-error p-10 font-medium">
                    <span class="material-symbols-outlined mr-2">error</span> Hệ thống lỗi: ${error.message}
                </div>`;
        }
    }

    // Kích hoạt hiển thị cấu phần đích
    targetContainer.style.display = 'flex';

    // Điều phối trạng thái hiển thị của thanh định hướng (Sidebar)
    syncSidebarUi(tabId);
}

// ==================== ĐỒNG BỘ GIAO DIỆN SIDEBAR ====================
function syncSidebarUi(tabId) {
    const desktopLinks = document.querySelectorAll('.nav-desktop-link');
    const activeDesktopClasses = ['bg-secondary-fixed', 'dark:bg-secondary-container', 'text-on-secondary-fixed', 'dark:text-on-secondary-container', 'rounded-full', 'border-l-4', 'border-primary'];
    const inactiveDesktopClasses = ['text-on-surface-variant', 'dark:text-surface-variant', 'hover:bg-surface-container-low', 'dark:hover:bg-surface-container-high', 'hover:translate-x-1', 'rounded-r-full', 'group-hover:text-primary', 'dark:group-hover:text-inverse-primary'];

    desktopLinks.forEach(link => {
        if (link.getAttribute('data-tab') === tabId) {
            link.classList.remove(...inactiveDesktopClasses);
            link.classList.add(...activeDesktopClasses);
        } else {
            link.classList.remove(...activeDesktopClasses);
            link.classList.add(...inactiveDesktopClasses);
        }
    });
}

// ==================== LOGIC PHÂN HỆ AI CHATBOT ====================
function initChatbotLogic(container) {
    const chatInput = container.querySelector('input[type="text"]');
    if (!chatInput) return;
    
    const sendBtn = chatInput.nextElementSibling;
    const chatHistory = container.querySelector('.overflow-y-auto');

    const sendMessage = () => {
        const text = chatInput.value.trim();
        if (!text) return;

        const userMsg = `
            <div class="flex gap-4 max-w-4xl mx-auto items-start animate-slide-up">
                <div class="w-8 h-8 rounded-full bg-secondary-container flex-shrink-0 flex items-center justify-center text-on-secondary-container mt-1 shadow-sm">
                    <span class="material-symbols-outlined text-[18px]">person</span>
                </div>
                <div class="flex-1">
                    <div class="font-body-lg text-body-lg text-on-surface whitespace-pre-wrap">${text}</div>
                </div>
            </div>`;
        chatHistory.insertAdjacentHTML('beforeend', userMsg);
        chatInput.value = '';
        chatHistory.scrollTop = chatHistory.scrollHeight;

        setTimeout(() => {
            const aiMsg = `
                <div class="flex gap-4 max-w-4xl mx-auto items-start animate-slide-up">
                    <div class="w-8 h-8 rounded-full bg-primary flex-shrink-0 flex items-center justify-center text-on-primary mt-1 shadow-sm animate-thinking">
                        <span class="material-symbols-outlined text-[18px]">smart_toy</span>
                    </div>
                    <div class="flex-1 space-y-6">
                        <div class="font-body-lg text-body-lg text-on-surface">
                            Đã ghi nhận yêu cầu: "${text}". Đang liên kết với các nút mạng logistics...
                        </div>
                    </div>
                </div>`;
            chatHistory.insertAdjacentHTML('beforeend', aiMsg);
            chatHistory.scrollTop = chatHistory.scrollHeight;
        }, 1000);
    };

    if (sendBtn) sendBtn.addEventListener('click', sendMessage);
    chatInput.addEventListener('keydown', (e) => { if (e.key === 'Enter') sendMessage(); });
}

// ==================== LOGIC PHÂN HỆ PREDICTOR (XGBOOST CORE) ====================
function initPredictorLogic(container) {
    const btnPredict = container.querySelector('button[type="button"]');
    if (!btnPredict) return;

    btnPredict.addEventListener('click', async () => {
        const sellerInput = container.querySelector('#seller-id');
        const customerInput = container.querySelector('#customer-id');
        const productInput = container.querySelector('#product-id');
        
        if(!sellerInput || !customerInput || !productInput) return;
        
        const sellerId = sellerInput.value.trim();
        const customerId = customerInput.value.trim();
        const productId = productInput.value.trim();

        if (!sellerId || !customerId || !productId) {
            alert("Vui lòng điền đầy đủ thông tin tham số đầu vào!");
            return;
        }

        const etaDisplay = container.querySelector('.text-shimmer');
        const bentoCards = container.querySelectorAll('.grid.grid-cols-2.gap-4 > div');
        
        let dateDisplay = bentoCards[0]?.querySelector('.font-headline-md');
        let distanceDisplay = bentoCards[1]?.querySelector('.font-headline-md');

        const originalBtnText = btnPredict.innerHTML;
        btnPredict.innerHTML = '<span class="material-symbols-outlined animate-spin mr-2">refresh</span> Processing...';
        if (etaDisplay) etaDisplay.innerText = '...';

        try {
            const response = await fetch('http://127.0.0.1:8000/api/v1/predict/', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    seller_id: sellerId,
                    customer_id: customerId,
                    product_id: productId
                })
            });

            const result = await response.json();

            if (response.ok) {
                if (etaDisplay) etaDisplay.innerText = result.estimated_days;
                if (distanceDisplay) distanceDisplay.innerText = Number(result.distance_km).toLocaleString('en-US') + ' km';
                if (dateDisplay && result.estimated_delivery_date) {
                    const dateObj = new Date(result.estimated_delivery_date);
                    dateDisplay.innerText = dateObj.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' });
                }
            } else {
                alert("Mô hình xử lý thất bại: " + (result.detail || "Tham số lỗi"));
                if (etaDisplay) etaDisplay.innerText = '0.0';
            }
        } catch (error) {
            console.error(error);
            alert("Lỗi kết nối: Không thể gửi yêu cầu đến cổng dịch vụ Backend.");
            if (etaDisplay) etaDisplay.innerText = '0.0';
        } finally {
            btnPredict.innerHTML = originalBtnText;
        }
    });
}

// Đảm bảo các hàm vĩ mô có thể truy cập toàn cục từ cấu trúc inline HTML onclick
window.switchTab = switchTab;