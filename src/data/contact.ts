export const address = 'info@paulitech.ca';

const inquiryBody =
	'Hi Pauli Technology Corp.,\n\nWhat I’m trying to sort out:\n\nAnything you should know (deadlines, current vendors, tools we use):\n\n';

export const mailto = (subject: string, body?: string) =>
	`mailto:${address}?subject=${encodeURIComponent(`${subject} - Pauli Technology Corp.`)}` +
	(body ? `&body=${encodeURIComponent(body)}` : '');

export const inquiryMailto = mailto('Inquiry', inquiryBody);
