'use strict';

const btnSubmit = document.getElementById('btnSubmit');
const select2 = $('.select2');
const selectPicker = $('.selectpicker');
const profileDetails = document.getElementById('profileDetails');
const formCheckInputs = document.querySelectorAll('.form-check-input-graduated');

const mail_btn = document.getElementById('mail_btn');

const degreeSection = document.querySelector('#degree');
const batchSection = document.querySelector('#infs_batch');
const sessionSection = document.querySelector('#du_session');
const formCheck = document.querySelectorAll('.place-status');
const countrySection = document.querySelector('#country_section');

// Flatpickr Initialization
flatpickr(profileDetails.querySelector('[name="date_of_birth"]'), {
  enableTime: false,
  dateFormat: 'Y-m-d'
});

// Bootstrap Select Initialization
if (selectPicker.length) {
  selectPicker.selectpicker();
}

// Select2 Initialization
if (select2.length) {
  select2.each(function () {
    $(this)
      .wrap('<div class="position-relative"></div>')
      .select2({
        placeholder: 'Select value',
        dropdownParent: $(this).parent()
      });
  });
}

formCheckInputs.forEach(function (input) {
  input.addEventListener('change', function (e) {
    const inputValue = e.target.id;
    if (inputValue === 'yes') {
      batchSection.classList.remove('d-none');
      degreeSection.classList.add('d-none');
      sessionSection.classList.add('d-none');
    } else if (inputValue === 'no') {
      batchSection.classList.add('d-none');
      sessionSection.classList.remove('d-none');
      degreeSection.classList.remove('d-none');
    }
  });
});

formCheck.forEach(function (input) {
  input.addEventListener('change', function (e) {
    const selectedValue = e.target.id;
    if (selectedValue === 'outside') {
      countrySection.classList.add('d-none');
    } else {
      countrySection.classList.remove('d-none');
    }
  });
});

// Stepper Initialization
const initializeStepper = (stepperSelector, btnNextSelector, btnPrevSelector, btnSubmitSelector) => {
  const wizard = document.querySelector(stepperSelector);
  if (wizard !== null) {
    const stepper = new Stepper(wizard, { linear: false });
    wizard.querySelectorAll(btnNextSelector).forEach(btnNext => {
      btnNext.addEventListener('click', event => {
        event.preventDefault();
        stepper.next();
      });
    });
    wizard.querySelectorAll(btnPrevSelector).forEach(btnPrev => {
      btnPrev.addEventListener('click', event => {
        event.preventDefault();
        stepper.previous();
      });
    });
    wizard.querySelector(btnSubmitSelector).addEventListener('click', () => {
      alert('Submitted..!!');
    });
  }
};

// document.getElementById('mail_btn').addEventListener('click', function () {
//   console.log('Button clicked!');
// });

mail_btn.addEventListener('click', event => {
  // fetch('https://infsaa.org/profile/api/userProfiles/1201/')
  //   .then(response => response.json()) // converts the response to JSON
  //   .then(data => {
  //     console.log(data);
  //     // do something (like update the DOM with the data)
  //   });
  fetch('https://infsaa.org/profile/api/userProfiles/', {
    method: 'POST', // Specify the HTTP method
    headers: {
      'Content-Type': 'application/json' // Indicate JSON data
    },
    body: JSON.stringify({ email: 'tuhinm.official@gmail.com' }) // Convert data to JSON format
  })
    .then(response => response.json()) // Parse the JSON response
    .then(data => console.log('Success:', data))
    .catch(error => console.error('Error:', error));
});

// Initialize Steppers
initializeStepper('.wizard-icons-example', '.btn-next', '.btn-prev', '.btn-submit');
initializeStepper('.wizard-vertical-icons-example', '.btn-next', '.btn-prev', '.btn-submit');
initializeStepper('.wizard-modern-icons-example', '.btn-next', '.btn-prev', '.btn-submit');
initializeStepper('.wizard-modern-vertical-icons-example', '.btn-next', '.btn-prev', '.btn-submit');
