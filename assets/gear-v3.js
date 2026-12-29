const pair = document.querySelector('#gear-pair');
function calculatePair() {
  const [m,z,w] = Array.from(pair.querySelectorAll('input'), el => el.valueAsNumber);
  const values = [m*z,m*w,m*(z+w)/2];
  pair.querySelectorAll('output').forEach((out,i) => {
    out.value = pair.checkValidity() && Number.isFinite(values[i]) ?
      Number(values[i].toFixed(6)) + ' mm' : '—';
  });
}
pair.addEventListener('input',calculatePair);
pair.addEventListener('submit',event => event.preventDefault());
calculatePair();
