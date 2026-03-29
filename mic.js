/**
 * Voice Input Module
 * ==================
 * Handles speech recognition for resume input using Web Speech API.
 * 
 * Features:
 * - Voice-to-text conversion
 * - Visual feedback during recording
 * - Error handling and browser compatibility check
 * 
 * Browser Support: Chrome, Edge (requires webkitSpeechRecognition)
 */

document.addEventListener("DOMContentLoaded", () => {
    // ===== DOM ELEMENT REFERENCES =====
    const micBtn = document.getElementById("mic-btn");
    const dots = document.getElementById("listeningDots");
    const input = document.getElementById("resumeInput");

    // ===== STATE MANAGEMENT =====
    let recognition;
    let isRecording = false;

    // ===== BROWSER COMPATIBILITY CHECK =====
    /**
     * Check if browser supports Web Speech API
     * Currently only Chrome and Edge have full support
     */
    if (!("webkitSpeechRecognition" in window)) {
        console.warn("Speech recognition not supported in this browser");
        micBtn.style.display = "none"; // Hide mic button
        alert("Voice input is not supported in your browser. Please use Chrome or Edge.");
        return;
    }

    // ===== INITIALIZE SPEECH RECOGNITION =====
    /**
     * Create and configure speech recognition instance
     */
    recognition = new webkitSpeechRecognition();
    
    // Configuration
    recognition.lang = "en-US";              // Language for recognition
    recognition.continuous = false;           // Stop after one sentence (fixed typo from 'continues')
    recognition.interimResults = false;       // Only return final results

    // ===== EVENT: START RECORDING =====
    /**
     * Handle microphone button click to start recording
     * Shows animated dots and hides mic button during recording
     */
    micBtn.addEventListener("click", () => {
        // Prevent multiple simultaneous recordings
        if (isRecording) return;

        // Update UI state
        isRecording = true;
        micBtn.classList.add("hidden");
        dots.classList.remove("hidden");

        try {
            // Start speech recognition
            recognition.start();
        } catch (error) {
            console.error("Failed to start recognition:", error);
            resetUI();
        }
    });

    // ===== EVENT: STOP RECORDING =====
    /**
     * Allow user to manually stop recording by clicking dots
     */
    dots.addEventListener("click", () => {
        if (!isRecording) return; // Fixed typo from 'returnn'

        recognition.stop();
    });

    // ===== EVENT: RECOGNITION RESULT =====
    /**
     * Handle successful speech recognition
     * Inserts transcribed text into textarea
     */
    recognition.onresult = (event) => {
        // Extract transcribed text from results
        const transcript = event.results[0][0].transcript;
        
        // Insert text into textarea
        input.value = transcript;
        
        // Trigger input event to update character count and enable submit button
        input.dispatchEvent(new Event('input'));
    };

    // ===== EVENT: RECOGNITION END =====
    /**
     * Reset UI when recording ends (naturally or manually)
     */
    recognition.onend = () => {
        resetUI();
    };

    // ===== EVENT: RECOGNITION ERROR =====
    /**
     * Handle errors during speech recognition
     * Common errors: no-speech, audio-capture, not-allowed
     */
    recognition.onerror = (event) => {
        console.error("Speech recognition error:", event.error);
        
        // Show user-friendly error messages
        let errorMessage = "Voice input failed. ";
        
        switch(event.error) {
            case 'no-speech':
                errorMessage += "No speech was detected. Please try again.";
                break;
            case 'audio-capture':
                errorMessage += "No microphone was found. Please check your device.";
                break;
            case 'not-allowed':
                errorMessage += "Microphone permission was denied. Please enable it in your browser settings.";
                break;
            default:
                errorMessage += "Please try again.";
        }
        
        alert(errorMessage);
        resetUI();
    };

    // ===== HELPER FUNCTIONS =====
    /**
     * Reset UI to initial state
     * Shows mic button and hides animated dots
     */
    function resetUI() {
        isRecording = false;
        dots.classList.add("hidden");
        micBtn.classList.remove("hidden");
    }
});