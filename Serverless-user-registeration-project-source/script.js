document.getElementById('registrationForm').addEventListener('submit', function(event) {
    event.preventDefault(); // Prevent the form from submitting the traditional way

    // Gather form data
    const formData = {
        first_name: document.getElementById('first_name').value,
        last_name: document.getElementById('last_name').value,
        class_apply: document.getElementById('class_apply').value,
        dob: document.getElementById('dob').value,
        parent_first_name: document.getElementById('parent_first_name').value,
        parent_last_name: document.getElementById('parent_last_name').value,
        address: document.getElementById('address').value,
        address2: document.getElementById('address2').value,
        city: document.getElementById('city').value,
        region: document.getElementById('region').value,
        postal_code: document.getElementById('postal_code').value,
        country: document.getElementById('country').value,
        phone: document.getElementById('phone').value,
        email: document.getElementById('email').value,
        signature: document.getElementById('signature').value
    };

    console.log('Form Data:', formData); // Debug: Log the form data to the console

    // Send the data as JSON using Fetch API
    fetch('https://mahgrsc4ab.execute-api.ap-south-1.amazonaws.com/prod/register', { // Replace with your actual API Gateway URL
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(formData)
    })
    .then(response => {
        if (!response.ok) {
            throw new Error('Network response was not ok: ' + response.statusText);
        }
        return response.json(); // Parse JSON response
    })
    .then(data => {
        console.log('Success:', data); // Log the successful response
        alert('Form successfully submitted!');
    })
    .catch((error) => {
        console.error('Error:', error);
        alert('There was an error submitting the form.');
    });
});
