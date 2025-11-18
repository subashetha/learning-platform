// Example data for medicines
let medicines = [
    { name: 'Paracetamol', dosage: 'Tablet', quantity: 20, price: 5, category: 'pain-relievers', brand: 'Brand 1', availability: 'in-stock' },
    { name: 'Ibuprofen', dosage: 'Tablet', quantity: 0, price: 8, category: 'pain-relievers', brand: 'Brand 2', availability: 'out-of-stock' },
    // Add more medicines here
];

function searchMedicine() {
    const searchInput = document.getElementById('search-input').value.toLowerCase();
    const medicineList = document.getElementById('medicine-list');
    medicineList.innerHTML = '';

    const filteredMedicines = medicines.filter(med => med.name.toLowerCase().includes(searchInput));

    if (filteredMedicines.length > 0) {
        filteredMedicines.forEach(med => {
            medicineList.innerHTML += `
                <div class="medicine-item">
                    <h3>Medicine Name: ${med.name}</h3>
                    <p>Dosage Form: ${med.dosage}</p>
                    <p>Quantity Available: ${med.quantity}</p>
                    <p>Price: $${med.price}</p>
                    <button onclick="viewDetails('${med.name}')">View Details</button>
                </div>
            `;
        });
    } else {
        medicineList.innerHTML = '<p>No medicines found.</p>';
    }
}

function viewDetails(medicineName) {
    const medicine = medicines.find(med => med.name === medicineName);
    document.getElementById('medicine-name').textContent = medicine.name;
    document.getElementById('medicine-description').textContent = `Description: Detailed information about ${medicine.name}.`;
    document.getElementById('medicine-side-effects').textContent = 'Side Effects: Nausea, headache.';
    document.getElementById('medicine-usage').textContent = `Usage Instructions: Take as prescribed by the doctor.`;
    document.getElementById('medicine-manufacturer').textContent = 'Manufacturer: PharmaCo';
    
    document.getElementById('medicine-modal').style.display = 'flex';
}

function closeModal() {
    document.getElementById('medicine-modal').style.display = 'none';
}
