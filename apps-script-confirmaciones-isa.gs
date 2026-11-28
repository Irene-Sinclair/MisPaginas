// ISA AIRWAYS — receptor de confirmaciones para Google Sheets.
// Vincular este script a la hoja "Isa 22 - Confirmaciones y elección de menú".
// Implementar como aplicación web: Ejecutar como "Yo", acceso "Cualquier persona".
// Copiar URL /exec en InvitacionIsa.html (const RSVP_ENDPOINT).
function doPost(e) {
  const p = e.parameter || {};
  const name = String(p.nombre || '').trim().slice(0,75);
  const menu = String(p.menu || '');
  if (!name || !['Tacos del Hogar','Yuca con chicharrón'].includes(menu)) {
    return ContentService.createTextOutput('Datos inválidos');
  }
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Confirmaciones');
  const lock = LockService.getScriptLock();
  lock.waitLock(15000);
  try { sheet.appendRow([new Date(), name, menu, 'Confirmado', 'Invitación web']); }
  finally { lock.releaseLock(); }
  return ContentService.createTextOutput('OK');
}
