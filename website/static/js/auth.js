function showSignup() {
    document.getElementById('login').classList.add('hidden');
    document.getElementById('signup').classList.remove('hidden');
}

function showLogin() {
    document.getElementById('signup').classList.add('hidden');
    document.getElementById('login').classList.remove('hidden');
}

function login() {
    const email = document.getElementById('loginUser').value.trim();
    const password = document.getElementById('loginPass').value;

    if (!email || !password) {
        alert('Please fill all fields.');
        return;
    }

    // Create a form to submit
    const form = document.createElement('form');
    form.method = 'POST';
    form.action = '/auth';

    const actionInput = document.createElement('input');
    actionInput.type = 'hidden';
    actionInput.name = 'action';
    actionInput.value = 'login';

    const emailInput = document.createElement('input');
    emailInput.type = 'hidden';
    emailInput.name = 'email';
    emailInput.value = email;

    const passInput = document.createElement('input');
    passInput.type = 'hidden';
    passInput.name = 'password';
    passInput.value = password;

    form.appendChild(actionInput);
    form.appendChild(emailInput);
    form.appendChild(passInput);
    document.body.appendChild(form);
    form.submit();
}

function acceptTerms() {
    const agreed = document.getElementById('agreeTerms').checked;
    if (!agreed) {
        alert('Please agree to the Terms and Conditions.');
        return;
    }
    
    // Disable the button to prevent multiple submissions
    const submitBtn = event.target;
    submitBtn.disabled = true;
    submitBtn.textContent = 'Creating Account...';
    
    // Submit the signup form
    document.getElementById('signupForm').submit();
}

function showTerms() {
    document.getElementById('signup').classList.add('hidden');
    document.getElementById('terms').classList.remove('hidden');
}
