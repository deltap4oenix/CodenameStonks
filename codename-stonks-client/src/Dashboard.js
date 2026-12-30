import React from 'react';
import { Div, Text, Container, Flex, Button } from 'atomize';
import CryptoPrice from './CryptoPrice';

// Common crypto frameworks/assets to surface on the dashboard.
const COINS = [
  { id: 'bitcoin', label: 'Bitcoin', symbol: 'BTC' },
  { id: 'ethereum', label: 'Ethereum', symbol: 'ETH' },
  { id: 'solana', label: 'Solana', symbol: 'SOL' },
  { id: 'cardano', label: 'Cardano', symbol: 'ADA' },
  { id: 'dogecoin', label: 'Dogecoin', symbol: 'DOGE' },
  { id: 'ripple', label: 'XRP', symbol: 'XRP' },
];

const TARGET = 'http://localhost:8000/invest/GetCryptoPrice/';

function Dashboard() {
  return (
    <Container>
      <Flex flexDir="column" align="center" p="2rem">
        <Text tag="h1" textSize="2rem" textWeight="800" m="0 0 0.25rem">
          CodenameStonks
        </Text>
        <Text textSize="0.9rem" textColor="gray600" m="0 0 2rem">
          Live crypto prices · CoinGecko
        </Text>

        <Flex flexWrap="wrap" justify="center" m={{ b: '2rem' }}>
          {COINS.map((coin) => (
            <Div
              key={coin.id}
              w={{ xs: '100%', sm: 'calc(50% - 1rem)', md: 'calc(33.333% - 1rem)' }}
              m="0.5rem"
              p="1.25rem"
              bg="white"
              rounded="lg"
              shadow="2"
              border="1px solid"
              borderColor="gray300"
            >
              <Text textSize="0.75rem" textColor="gray500" textWeight="600" m="0">
                {coin.symbol}
              </Text>
              <Text tag="h2" textSize="1.1rem" textWeight="700" m="0.25rem 0">
                {coin.label}
              </Text>
              <CryptoPrice target={TARGET} coin={coin.id} />
            </Div>
          ))}
        </Flex>

        <Button
          bg="info700"
          hoverBg="info800"
          rounded="lg"
          p={{ x: '1.5rem', y: '0.75rem' }}
          onClick={() => window.location.reload()}
        >
          Refresh
        </Button>
      </Flex>
    </Container>
  );
}

export default Dashboard;
