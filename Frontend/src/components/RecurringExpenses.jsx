import { useEffect, useState } from "react";
import { getRecurringExpenses } from "../api";
import { Repeat, Calendar, DollarSign, Activity, AlertCircle, Loader2 } from "lucide-react";

export function RecurringExpenses() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getRecurringExpenses()
      .then((res) => setData(res.data))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <div className="card" style={{ padding: '24px', display: 'flex', justifyContent: 'center', minHeight: 200, alignItems: 'center' }}>
        <Loader2 className="muted" size={32} style={{ animation: 'spin 1s linear infinite' }} />
      </div>
    );
  }

  return (
    <div className="card" style={{ 
      padding: '28px', 
      background: 'linear-gradient(160deg, #ffffff 0%, #f9fafb 100%)',
      border: '1px solid #E2E8F0',
      boxShadow: '0 10px 40px -10px rgba(0,0,0,0.03)',
      overflow: 'hidden',
      position: 'relative',
      borderRadius: '24px'
    }}>
      {/* Decorative background element */}
      <div style={{
        position: 'absolute',
        top: -60,
        right: -60,
        width: 180,
        height: 180,
        background: 'radial-gradient(circle, rgba(67, 24, 255, 0.04) 0%, rgba(255,255,255,0) 70%)',
        borderRadius: '50%',
        pointerEvents: 'none'
      }} />

      <div style={{ display: 'flex', alignItems: 'center', gap: 16, marginBottom: 32 }}>
        <div style={{ 
          background: 'linear-gradient(135deg, #EEF2FF 0%, #E0E7FF 100%)', 
          color: '#4318FF', 
          padding: '12px', 
          borderRadius: '14px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          boxShadow: '0 8px 16px -4px rgba(67, 24, 255, 0.15), inset 0 2px 4px rgba(255,255,255,0.5)'
        }}>
          <Repeat size={26} strokeWidth={2.5} />
        </div>
        <div>
          <h2 style={{ margin: 0, fontSize: '1.5rem', fontWeight: 800, color: '#0F172A', letterSpacing: '-0.02em' }}>Recurring Expenses</h2>
          <p style={{ margin: '6px 0 0 0', color: '#64748B', fontSize: '0.95rem', fontWeight: 500 }}>AI automatically detects hidden subscriptions and repeat payments.</p>
        </div>
      </div>

      {data.length === 0 ? (
        <div style={{ 
          padding: '48px 24px', 
          background: '#F8FAFC', 
          borderRadius: '16px', 
          display: 'flex', 
          flexDirection: 'column', 
          alignItems: 'center', 
          gap: 16,
          border: '2px dashed #E2E8F0'
        }}>
          <div style={{ background: '#F1F5F9', padding: '16px', borderRadius: '50%' }}>
            <Activity size={36} color="#94A3B8" />
          </div>
          <p style={{ margin: 0, color: '#475569', fontWeight: 600, fontSize: '1.1rem' }}>No predictive patterns found yet</p>
          <p style={{ margin: 0, color: '#94A3B8', fontSize: '0.9rem', textAlign: 'center', maxWidth: 300 }}>Upload a few more invoices. Our engine needs at least 2 consecutive payments to identify a recurrence.</p>
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: 20 }}>
          {data.map((item, idx) => (
            <div key={idx} style={{
              background: '#ffffff',
              border: '1px solid #E2E8F0',
              borderRadius: '20px',
              padding: '24px',
              transition: 'all 0.3s cubic-bezier(0.4, 0, 0.2, 1)',
              cursor: 'default',
              boxShadow: '0 4px 12px rgba(0,0,0,0.02)',
              position: 'relative',
              overflow: 'hidden',
              display: 'flex',
              flexDirection: 'column',
              justifyContent: 'space-between'
            }}
            onMouseEnter={(e) => {
              e.currentTarget.style.transform = 'translateY(-6px)';
              e.currentTarget.style.boxShadow = '0 20px 40px -10px rgba(67, 24, 255, 0.1)';
              e.currentTarget.style.borderColor = '#C7D2FE';
            }}
            onMouseLeave={(e) => {
              e.currentTarget.style.transform = 'translateY(0)';
              e.currentTarget.style.boxShadow = '0 4px 12px rgba(0,0,0,0.02)';
              e.currentTarget.style.borderColor = '#E2E8F0';
            }}
            >
              <div>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 20 }}>
                  <h3 style={{ margin: 0, fontSize: '1.25rem', fontWeight: 700, color: '#1E293B', textTransform: 'capitalize', wordBreak: 'break-word', paddingRight: '10px' }}>
                    {item.vendor}
                  </h3>
                  <span style={{ 
                    background: item.frequency === 'monthly' ? '#EFF6FF' : '#ECFDF5', 
                    color: item.frequency === 'monthly' ? '#2563EB' : '#059669',
                    border: item.frequency === 'monthly' ? '1px solid #BFDBFE' : '1px solid #A7F3D0',
                    padding: '6px 14px',
                    borderRadius: '24px',
                    fontSize: '0.75rem',
                    fontWeight: 700,
                    textTransform: 'uppercase',
                    letterSpacing: '0.05em',
                    display: 'flex',
                    alignItems: 'center',
                    gap: 6,
                    whiteSpace: 'nowrap'
                  }}>
                    <Calendar size={13} strokeWidth={2.5} /> {item.frequency}
                  </span>
                </div>
                
                <div style={{ display: 'flex', alignItems: 'baseline', gap: 8, marginBottom: 20 }}>
                  <span style={{ fontSize: '2.1rem', fontWeight: 800, color: '#4318FF', letterSpacing: '-0.03em', lineHeight: 1 }}>
                    ${item.avgAmount.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                  </span>
                  <span style={{ color: '#64748B', fontSize: '0.95rem', fontWeight: 600 }}>/ {item.frequency === 'monthly' ? 'mo' : item.frequency === 'weekly' ? 'wk' : 'yr'}</span>
                </div>
              </div>

              <div style={{ display: 'flex', alignItems: 'center', gap: 6, color: '#94A3B8', fontSize: '0.85rem', fontWeight: 500, backgroundColor: '#F8FAFC', padding: '10px 14px', borderRadius: '10px' }}>
                <AlertCircle size={15} /> 
                <span>Confidence from <strong>{item.count} matched</strong> invoices</span>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
