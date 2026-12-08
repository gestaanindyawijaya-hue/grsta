function jalankanSimulasiPython() {
  const porsi = parseInt(document.getElementById('inputPorsi').value) || 0;
  const hargaPorsi = 15000;
  const modalPorsi = 9000;
  const omzet = porsi * hargaPorsi;
  const labaBersih = porsi * (hargaPorsi - modalPorsi);

  const output = document.getElementById('outputTerminal');
  output.textContent = `> Terjual: ${porsi} porsi | Omzet: Rp${omzet.toLocaleString('id-ID')} | Laba: Rp${labaBersih.toLocaleString('id-ID')}`;
}