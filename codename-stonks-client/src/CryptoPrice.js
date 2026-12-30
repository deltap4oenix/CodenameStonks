import React, { useState, useEffect } from 'react';

function CryptoPrice(props) {
  const [price, setPrice] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let cancelled = false;

    async function fetchPrice() {
      setLoading(true);
      setError(null);
      try {
        const url = `${props.target}${props.coin}`;
        const res = await fetch(url);
        if (!res.ok) {
          throw new Error(`HTTP ${res.status}`);
        }
        const data = await res.json();
        if (!cancelled) {
          if (data.error) {
            setError(data.error);
          } else {
            setPrice(data);
          }
        }
      } catch (e) {
        if (!cancelled) setError(e.message);
      } finally {
        if (!cancelled) setLoading(false);
      }
    }

    fetchPrice();
    return () => { cancelled = true; };
  }, [props.target, props.coin]);

  if (loading) return <div className="crypto-price">Loading {props.coin}…</div>;
  if (error) return <div className="crypto-price">Error: {error}</div>;
  if (!price) return null;

  const change = price.change_24h_pct;
  const changeClass = change > 0 ? 'up' : change < 0 ? 'down' : 'flat';
  const changeStr = change == null ? '' : `${change > 0 ? '+' : ''}${change.toFixed(2)}%`;

  return (
    <div className="crypto-price">
      <span className="coin-name">{price.coin}</span>
      <span className="coin-usd">
        ${price.price_usd != null ? price.price_usd.toLocaleString() : '—'}
      </span>
      {changeStr && <span className={`coin-change ${changeClass}`}>{changeStr}</span>}
    </div>
  );
}

export default CryptoPrice;
