// ===================================
// COLOR PALETTE EXTRACTOR - APP.JS
// Shared JavaScript functions
// ===================================

// === UTILITY FUNCTIONS ===

/**
 * Copy text to clipboard with visual feedback
 */
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showNotification(`Colore copiato: ${text}`, text);
    }).catch(err => {
        console.error('Errore durante la copia:', err);
        alert('Impossibile copiare negli appunti');
    });
}

/**
 * Show notification with custom styling
 */
function showNotification(message, backgroundColor = '#667eea') {
    const notification = document.createElement('div');
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        bottom: 20px;
        right: 20px;
        background: ${backgroundColor};
        color: ${isColorDark(backgroundColor) ? 'white' : 'black'};
        padding: 1rem 1.5rem;
        border-radius: 12px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        z-index: 10000;
        font-weight: 600;
        animation: slideInRight 0.3s ease;
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.opacity = '0';
        notification.style.transform = 'translateY(20px)';
        notification.style.transition = 'all 0.3s ease';
        setTimeout(() => {
            if (notification.parentNode) {
                document.body.removeChild(notification);
            }
        }, 300);
    }, 2500);
}

/**
 * Check if a color is dark (for contrast calculation)
 */
function isColorDark(color) {
    // Handle hex colors
    if (color.startsWith('#')) {
        const r = parseInt(color.substr(1, 2), 16);
        const g = parseInt(color.substr(3, 2), 16);
        const b = parseInt(color.substr(5, 2), 16);
        return (r * 0.299 + g * 0.587 + b * 0.114) < 128;
    }
    
    // Handle rgb/rgba colors
    if (color.startsWith('rgb')) {
        const rgb = color.match(/\d+/g);
        if (rgb && rgb.length >= 3) {
            const r = parseInt(rgb[0]);
            const g = parseInt(rgb[1]);
            const b = parseInt(rgb[2]);
            return (r * 0.299 + g * 0.587 + b * 0.114) < 128;
        }
    }
    
    return false;
}

// === DRAG AND DROP HANDLERS ===

/**
 * Initialize drag and drop for file upload
 */
function initializeDragAndDrop(dropZoneElement, fileInputElement, onFileSelect) {
    if (!dropZoneElement || !fileInputElement) {
        console.warn('Drag and drop: elementi mancanti');
        return;
    }
    
    // Prevent default drag behaviors
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZoneElement.addEventListener(eventName, (e) => {
            e.preventDefault();
            e.stopPropagation();
        }, false);
    });
    
    // Highlight drop zone when dragging
    ['dragenter', 'dragover'].forEach(eventName => {
        dropZoneElement.addEventListener(eventName, () => {
            dropZoneElement.classList.add('drag-over');
        }, false);
    });
    
    // Remove highlight when leaving or dropping
    ['dragleave', 'drop'].forEach(eventName => {
        dropZoneElement.addEventListener(eventName, () => {
            dropZoneElement.classList.remove('drag-over');
        }, false);
    });
    
    // Handle dropped files
    dropZoneElement.addEventListener('drop', (e) => {
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            fileInputElement.files = files;
            if (onFileSelect) {
                onFileSelect(files[0]);
            }
        }
    }, false);
}

// === FLASH MESSAGES ===

/**
 * Initialize flash message close buttons
 */
function initializeFlashMessages() {
    document.addEventListener('DOMContentLoaded', () => {
        const closeButtons = document.querySelectorAll('.close-flash');
        
        closeButtons.forEach(button => {
            button.addEventListener('click', () => {
                const flashMessage = button.parentElement;
                flashMessage.style.opacity = '0';
                setTimeout(() => {
                    flashMessage.style.display = 'none';
                }, 300);
            });
        });
        
        // Auto-hide flash messages after 5 seconds
        setTimeout(() => {
            document.querySelectorAll('.flash-message').forEach(message => {
                message.style.opacity = '0';
                setTimeout(() => {
                    message.style.display = 'none';
                }, 300);
            });
        }, 5000);
    });
}

// === LOADING SPINNER ===

/**
 * Show loading spinner
 */
function showLoading(spinnerElement) {
    if (spinnerElement) {
        spinnerElement.classList.remove('hidden');
    }
}

/**
 * Hide loading spinner
 */
function hideLoading(spinnerElement) {
    if (spinnerElement) {
        spinnerElement.classList.add('hidden');
    }
}

// === COLOR PALETTE DOWNLOAD ===

/**
 * Download color palette as PNG
 */
function downloadPalette(colors, filename = 'palette.png') {
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    
    const boxSize = 120;
    const padding = 20;
    
    canvas.width = colors.length * (boxSize + padding) + padding;
    canvas.height = boxSize + padding * 2;
    
    // White background
    ctx.fillStyle = 'white';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    
    // Draw color boxes
    colors.forEach((color, i) => {
        const x = padding + i * (boxSize + padding);
        const y = padding;
        
        ctx.fillStyle = color;
        ctx.fillRect(x, y, boxSize, boxSize);
        
        // Border
        ctx.strokeStyle = '#ddd';
        ctx.lineWidth = 2;
        ctx.strokeRect(x, y, boxSize, boxSize);
    });
    
    // Download
    const link = document.createElement('a');
    link.download = filename;
    link.href = canvas.toDataURL('image/png');
    link.click();
}

// === FORM VALIDATION ===

/**
 * Validate form fields
 */
function validateForm(formElement) {
    const inputs = formElement.querySelectorAll('input[required], textarea[required], select[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            isValid = false;
            input.classList.add('error');
            input.style.borderColor = '#dc3545';
        } else {
            input.classList.remove('error');
            input.style.borderColor = '';
        }
    });
    
    return isValid;
}

// === PALETTE DELETION ===

/**
 * Delete palette with confirmation
 */
function deletePalette(paletteId, csrfToken = null) {
    if (!confirm('Sei sicuro di voler eliminare questa palette?')) {
        return;
    }
    
    const headers = {
        'Content-Type': 'application/json',
    };
    
    if (csrfToken) {
        headers['X-CSRFToken'] = csrfToken;
    }
    
    fetch(`/delete_palette/${paletteId}`, {
        method: 'POST',
        headers: headers
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            const paletteCard = document.getElementById(`palette-${paletteId}`);
            if (paletteCard) {
                paletteCard.style.opacity = '0';
                paletteCard.style.transform = 'scale(0.8)';
                setTimeout(() => {
                    paletteCard.remove();
                    
                    // Check if no more palettes
                    const paletteGrid = document.querySelector('.palette-grid');
                    if (paletteGrid && paletteGrid.children.length === 0) {
                        paletteGrid.innerHTML = '<p>Non hai ancora salvato nessuna palette. <a href="/">Inizia ora!</a></p>';
                    }
                }, 300);
            }
            showNotification('Palette eliminata con successo', '#28a745');
        } else {
            showNotification('Errore durante l\'eliminazione: ' + data.error, '#dc3545');
        }
    })
    .catch(error => {
        console.error('Errore:', error);
        showNotification('Si è verificato un errore durante l\'eliminazione', '#dc3545');
    });
}

// === SMOOTH SCROLL ===

/**
 * Smooth scroll to element
 */
function smoothScrollTo(element, offset = 0) {
    if (!element) return;
    
    const targetPosition = element.getBoundingClientRect().top + window.pageYOffset - offset;
    
    window.scrollTo({
        top: targetPosition,
        behavior: 'smooth'
    });
}

// === INITIALIZATION ===

// Initialize flash messages on page load
initializeFlashMessages();

// Make functions globally available
window.copyToClipboard = copyToClipboard;
window.showNotification = showNotification;
window.isColorDark = isColorDark;
window.initializeDragAndDrop = initializeDragAndDrop;
window.showLoading = showLoading;
window.hideLoading = hideLoading;
window.downloadPalette = downloadPalette;
window.validateForm = validateForm;
window.deletePalette = deletePalette;
window.smoothScrollTo = smoothScrollTo;

console.log('✅ App.js caricato - Funzioni condivise disponibili');
