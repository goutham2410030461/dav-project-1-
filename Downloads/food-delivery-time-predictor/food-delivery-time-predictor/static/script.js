document.getElementById("predictForm").addEventListener("submit", async function(e){
  e.preventDefault();
  const formData = new FormData(this);
  const resultDiv = document.getElementById("result");
  resultDiv.textContent = "Calculating...";
  try{
    const res = await fetch("/predict", { method:"POST", body: formData });
    const data = await res.json();
    if(!res.ok || data.error){
      resultDiv.textContent = "Error: " + (data.error || "Unknown error");
      resultDiv.style.color = "#ffb4b4";
      return;
    }
    resultDiv.style.color = "#d1fafe";
    resultDiv.textContent = `Predicted Delivery Time: ${data.predicted_time} minutes`;
  }catch(err){
    resultDiv.textContent = "Network error. Please try again.";
    resultDiv.style.color = "#ffb4b4";
  }
});
