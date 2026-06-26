// Minimal TypeScript client for the order backend.
// Calls the API routes and formats responses for display.

export interface OrderItem {
  product_id: number;
  quantity: number;
}

export async function createOrder(
  userId: number,
  items: OrderItem[]
): Promise<any> {
  const response = await fetch('/api/orders', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ user_id: userId, items }),
  });
  return response.json();
}

export async function fetchOrder(orderId: number): Promise<any> {
  const response = await fetch(`/api/orders/${orderId}`);
  return response.json();
}

export function formatOrderSummary(order: any): string {
  const lines = order.products.map((p: any) => `${p.quantity} x ${p.name}`);
  return `${lines.join(', ')} — total $${order.total.toFixed(2)}`;
}
