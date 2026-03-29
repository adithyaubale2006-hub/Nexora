/**
 * PDF Upload Handler
 * ==================
 * Manages PDF file upload, preview, and removal functionality.
 * 
 * Features:
 * - File selection handling
 * - File name preview
 * - Remove file functionality
 * - Form validation integration
 */

document.addEventListener("DOMContentLoaded", () => {
    // ===== DOM ELEMENT REFERENCES =====
    const pdfInput = document.getElementById("pdfUpload");       // Hidden file input
    const filePreview = document.getElementById("filePreview"); // Preview container
    const fileName = document.getElementById("fileName");        // Display file name
    const removeFile = document.getElementById("removeFile");    // Remove button

    // ===== EVENT: FILE SELECTION =====
    /**
     * Handle PDF file selection
     * Shows preview with file name when user selects a file
     */
    pdfInput.addEventListener("change", () => {
        // Check if at least one file was selected
        if (pdfInput.files.length > 0) {
            // Get the selected file
            const selectedFile = pdfInput.files[0];
            
            // Display file name in preview
            fileName.textContent = selectedFile.name;
            
            // Show the preview container
            filePreview.style.display = "flex";
            
            // Optional: Validate file size
            const maxSize = 10 * 1024 * 1024; // 10MB
            if (selectedFile.size > maxSize) {
                alert("File size exceeds 10MB. Please choose a smaller file.");
                resetFileInput();
                return;
            }
            
            // Optional: Validate file type
            if (!selectedFile.name.toLowerCase().endsWith('.pdf')) {
                alert("Please select a PDF file.");
                resetFileInput();
                return;
            }
        }
    });

    // ===== EVENT: REMOVE FILE =====
    /**
     * Handle file removal when user clicks the remove button
     * Clears file input and hides preview
     */
    removeFile.addEventListener("click", () => {
        resetFileInput();
    });

    // ===== HELPER FUNCTIONS =====
    /**
     * Reset file input to initial state
     * Clears selected file and hides preview
     */
    function resetFileInput() {
        // Clear the file input
        pdfInput.value = "";
        
        // Hide the preview container
        filePreview.style.display = "none";
        
        // Clear the file name display
        fileName.textContent = "";
        
        // Trigger form validation check
        // This will disable submit button if no text is entered
        if (typeof checkInputs === 'function') {
            checkInputs();
        }
    }
});