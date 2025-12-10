import React from 'react'

export default function AppointmentConfirmation({ booking }) {
  if (!booking) return null
  return (
    <div style={{ padding: 20, background: '#e7ffe7', marginTop: 20, borderRadius: 8 }}>
      <h3>Appointment Confirmed</h3>
      <p><b>Booking ID:</b> {booking.booking_id}</p>
      <p><b>Status:</b> {booking.status}</p>
      <p><b>Code:</b> {booking.confirmation_code}</p>
      <p><b>Date:</b> {booking.details?.date} <b>Start:</b> {booking.details?.start}</p>
    </div>
  )
}
