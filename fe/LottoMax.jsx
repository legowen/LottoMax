import React, { useState, useEffect } from 'react';

// Simulated frequency data based on typical lottery patterns
const frequencyData = {
  1: 85, 2: 92, 3: 78, 4: 88, 5: 95, 6: 72, 7: 89, 8: 76, 9: 91, 10: 84,
  11: 79, 12: 93, 13: 67, 14: 86, 15: 90, 16: 73, 17: 87, 18: 81, 19: 94, 20: 77,
  21: 83, 22: 88, 23: 71, 24: 92, 25: 80, 26: 75, 27: 89, 28: 82, 29: 96, 30: 74,
  31: 85, 32: 78, 33: 91, 34: 69, 35: 87, 36: 83, 37: 76, 38: 90, 39: 72, 40: 88,
  41: 79, 42: 93, 43: 70, 44: 86, 45: 82, 46: 74, 47: 91, 48: 77, 49: 89, 50: 68
};

// Simulated "deep learning" prediction based on weighted probabilities
const generatePrediction = () => {
  const weights = Object.entries(frequencyData).map(([num, freq]) => ({
    number: parseInt(num),
    weight: freq + Math.random() * 30
  }));
  
  weights.sort((a, b) => b.weight - a.weight);
  const selected = weights.slice(0, 7).map(w => w.number).sort((a, b) => a - b);
  
  return selected;
};

const getBallColor = (number) => {
  if (number <= 10) return { bg: 'linear-gradient(145deg, #ff6b6b, #c0392b)', shadow: '#c0392b' };
  if (number <= 20) return { bg: 'linear-gradient(145deg, #f39c12, #d68910)', shadow: '#d68910' };
  if (number <= 30) return { bg: 'linear-gradient(145deg, #2ecc71, #27ae60)', shadow: '#27ae60' };
  if (number <= 40) return { bg: 'linear-gradient(145deg, #3498db, #2980b9)', shadow: '#2980b9' };
  return { bg: 'linear-gradient(145deg, #9b59b6, #8e44ad)', shadow: '#8e44ad' };
};

const LottoBall = ({ number, delay, isRevealed }) => {
  const colors = getBallColor(number);
  
  return (
    <div
      style={{
        width: '80px',
        height: '80px',
        borderRadius: '50%',
        background: isRevealed ? colors.bg : 'linear-gradient(145deg, #34495e, #2c3e50)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        fontSize: '28px',
        fontWeight: '800',
        color: 'white',
        boxShadow: isRevealed 
          ? `0 8px 25px ${colors.shadow}80, inset 0 -5px 15px rgba(0,0,0,0.3), inset 0 5px 15px rgba(255,255,255,0.2)`
          : '0 8px 25px rgba(0,0,0,0.4), inset 0 -5px 15px rgba(0,0,0,0.3)',
        transform: isRevealed ? 'scale(1) rotateY(0deg)' : 'scale(0.8) rotateY(180deg)',
        opacity: isRevealed ? 1 : 0.5,
        transition: `all 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55) ${delay}s`,
        fontFamily: "'Oswald', sans-serif",
        textShadow: '0 2px 4px rgba(0,0,0,0.3)',
        position: 'relative',
        overflow: 'hidden'
      }}
    >
      {isRevealed && (
        <>
          <div style={{
            position: 'absolute',
            top: '10px',
            left: '15px',
            width: '20px',
            height: '20px',
            background: 'rgba(255,255,255,0.4)',
            borderRadius: '50%',
            filter: 'blur(5px)'
          }} />
          <div style={{
            position: 'absolute',
            top: '18px',
            left: '22px',
            width: '8px',
            height: '8px',
            background: 'rgba(255,255,255,0.6)',
            borderRadius: '50%'
          }} />
        </>
      )}
      {isRevealed ? number : '?'}
    </div>
  );
};

const FrequencyBar = ({ number, frequency, maxFreq }) => {
  const colors = getBallColor(number);
  const width = (frequency / maxFreq) * 100;
  
  return (
    <div style={{
      display: 'flex',
      alignItems: 'center',
      gap: '8px',
      marginBottom: '4px'
    }}>
      <span style={{
        width: '24px',
        fontSize: '11px',
        fontWeight: '600',
        color: '#94a3b8',
        textAlign: 'right'
      }}>{number}</span>
      <div style={{
        flex: 1,
        height: '8px',
        background: 'rgba(255,255,255,0.05)',
        borderRadius: '4px',
        overflow: 'hidden'
      }}>
        <div style={{
          width: `${width}%`,
          height: '100%',
          background: colors.bg,
          borderRadius: '4px',
          transition: 'width 0.5s ease'
        }} />
      </div>
    </div>
  );
};

export default function LottoMax() {
  const [numbers, setNumbers] = useState([]);
  const [isGenerating, setIsGenerating] = useState(false);
  const [isRevealed, setIsRevealed] = useState(false);
  const [history, setHistory] = useState([]);
  const [modelStatus, setModelStatus] = useState('ready');
  
  const maxFreq = Math.max(...Object.values(frequencyData));

  const handleGenerate = async () => {
    setIsGenerating(true);
    setIsRevealed(false);
    setModelStatus('predicting');
    
    // Simulate model inference time
    await new Promise(resolve => setTimeout(resolve, 1500));
    
    const prediction = generatePrediction();
    setNumbers(prediction);
    setModelStatus('ready');
    
    await new Promise(resolve => setTimeout(resolve, 300));
    setIsRevealed(true);
    setIsGenerating(false);
    
    setHistory(prev => [prediction, ...prev].slice(0, 5));
  };

  return (
    <div style={{
      minHeight: '100vh',
      background: 'linear-gradient(135deg, #0f0c29 0%, #1a1a2e 50%, #16213e 100%)',
      padding: '40px 20px',
      fontFamily: "'Poppins', sans-serif",
      position: 'relative',
      overflow: 'hidden'
    }}>
      {/* Background decoration */}
      <div style={{
        position: 'absolute',
        top: '-200px',
        right: '-200px',
        width: '600px',
        height: '600px',
        background: 'radial-gradient(circle, rgba(155,89,182,0.1) 0%, transparent 70%)',
        pointerEvents: 'none'
      }} />
      <div style={{
        position: 'absolute',
        bottom: '-150px',
        left: '-150px',
        width: '500px',
        height: '500px',
        background: 'radial-gradient(circle, rgba(52,152,219,0.1) 0%, transparent 70%)',
        pointerEvents: 'none'
      }} />
      
      <div style={{
        maxWidth: '900px',
        margin: '0 auto',
        position: 'relative',
        zIndex: 1
      }}>
        {/* Header */}
        <div style={{
          textAlign: 'center',
          marginBottom: '50px'
        }}>
          <div style={{
            display: 'inline-flex',
            alignItems: 'center',
            gap: '12px',
            marginBottom: '16px'
          }}>
            <div style={{
              width: '40px',
              height: '40px',
              background: 'linear-gradient(145deg, #f39c12, #e74c3c)',
              borderRadius: '50%',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '20px'
            }}>🎰</div>
            <h1 style={{
              fontSize: '48px',
              fontWeight: '800',
              background: 'linear-gradient(135deg, #f39c12, #e74c3c, #9b59b6)',
              WebkitBackgroundClip: 'text',
              WebkitTextFillColor: 'transparent',
              margin: 0,
              letterSpacing: '-1px',
              fontFamily: "'Oswald', sans-serif",
              textTransform: 'uppercase'
            }}>LottoMax AI</h1>
          </div>
          <p style={{
            color: '#64748b',
            fontSize: '16px',
            margin: 0,
            fontWeight: '400'
          }}>
            Deep Learning Based Number Generator
          </p>
        </div>

        {/* Model Status */}
        <div style={{
          background: 'rgba(255,255,255,0.03)',
          borderRadius: '16px',
          padding: '20px 24px',
          marginBottom: '30px',
          border: '1px solid rgba(255,255,255,0.05)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between'
        }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
            <div style={{
              width: '10px',
              height: '10px',
              borderRadius: '50%',
              background: modelStatus === 'ready' ? '#2ecc71' : '#f39c12',
              boxShadow: modelStatus === 'ready' 
                ? '0 0 10px #2ecc71' 
                : '0 0 10px #f39c12',
              animation: modelStatus === 'predicting' ? 'pulse 1s infinite' : 'none'
            }} />
            <span style={{ color: '#94a3b8', fontSize: '14px' }}>
              {modelStatus === 'ready' ? 'LSTM Model Ready' : 'Predicting...'}
            </span>
          </div>
          <div style={{ 
            color: '#64748b', 
            fontSize: '12px',
            fontFamily: 'monospace'
          }}>
            tensorflow.keras | epochs: 300
          </div>
        </div>

        {/* Main Card */}
        <div style={{
          background: 'linear-gradient(145deg, rgba(255,255,255,0.05), rgba(255,255,255,0.02))',
          borderRadius: '24px',
          padding: '40px',
          marginBottom: '30px',
          border: '1px solid rgba(255,255,255,0.08)',
          backdropFilter: 'blur(10px)'
        }}>
          {/* Ball Display */}
          <div style={{
            display: 'flex',
            justifyContent: 'center',
            gap: '16px',
            flexWrap: 'wrap',
            marginBottom: '40px',
            minHeight: '100px'
          }}>
            {(numbers.length > 0 ? numbers : [0,0,0,0,0,0,0]).map((num, idx) => (
              <LottoBall 
                key={idx} 
                number={num} 
                delay={idx * 0.15}
                isRevealed={isRevealed && num !== 0}
              />
            ))}
          </div>

          {/* Generate Button */}
          <div style={{ textAlign: 'center' }}>
            <button
              onClick={handleGenerate}
              disabled={isGenerating}
              style={{
                background: isGenerating 
                  ? 'linear-gradient(145deg, #34495e, #2c3e50)'
                  : 'linear-gradient(145deg, #e74c3c, #c0392b)',
                border: 'none',
                borderRadius: '50px',
                padding: '18px 60px',
                fontSize: '18px',
                fontWeight: '700',
                color: 'white',
                cursor: isGenerating ? 'not-allowed' : 'pointer',
                boxShadow: isGenerating 
                  ? 'none'
                  : '0 10px 30px rgba(231,76,60,0.4)',
                transform: isGenerating ? 'scale(0.98)' : 'scale(1)',
                transition: 'all 0.3s ease',
                fontFamily: "'Poppins', sans-serif",
                letterSpacing: '1px',
                textTransform: 'uppercase'
              }}
              onMouseEnter={(e) => {
                if (!isGenerating) {
                  e.target.style.transform = 'scale(1.05)';
                  e.target.style.boxShadow = '0 15px 40px rgba(231,76,60,0.5)';
                }
              }}
              onMouseLeave={(e) => {
                if (!isGenerating) {
                  e.target.style.transform = 'scale(1)';
                  e.target.style.boxShadow = '0 10px 30px rgba(231,76,60,0.4)';
                }
              }}
            >
              {isGenerating ? (
                <span style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
                  <span style={{
                    width: '20px',
                    height: '20px',
                    border: '3px solid rgba(255,255,255,0.3)',
                    borderTopColor: 'white',
                    borderRadius: '50%',
                    animation: 'spin 1s linear infinite'
                  }} />
                  Generating...
                </span>
              ) : '🎲 Generate Numbers'}
            </button>
          </div>
        </div>

        {/* Stats Grid */}
        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))',
          gap: '20px',
          marginBottom: '30px'
        }}>
          {/* Frequency Chart */}
          <div style={{
            background: 'rgba(255,255,255,0.03)',
            borderRadius: '16px',
            padding: '24px',
            border: '1px solid rgba(255,255,255,0.05)'
          }}>
            <h3 style={{
              color: '#e2e8f0',
              fontSize: '14px',
              fontWeight: '600',
              marginBottom: '16px',
              textTransform: 'uppercase',
              letterSpacing: '1px'
            }}>📊 Number Frequency</h3>
            <div style={{ maxHeight: '200px', overflowY: 'auto', paddingRight: '8px' }}>
              {Object.entries(frequencyData).slice(0, 20).map(([num, freq]) => (
                <FrequencyBar 
                  key={num} 
                  number={parseInt(num)} 
                  frequency={freq}
                  maxFreq={maxFreq}
                />
              ))}
            </div>
          </div>

          {/* History */}
          <div style={{
            background: 'rgba(255,255,255,0.03)',
            borderRadius: '16px',
            padding: '24px',
            border: '1px solid rgba(255,255,255,0.05)'
          }}>
            <h3 style={{
              color: '#e2e8f0',
              fontSize: '14px',
              fontWeight: '600',
              marginBottom: '16px',
              textTransform: 'uppercase',
              letterSpacing: '1px'
            }}>🕐 Generation History</h3>
            {history.length === 0 ? (
              <p style={{ color: '#64748b', fontSize: '14px', textAlign: 'center', margin: '40px 0' }}>
                No numbers generated yet
              </p>
            ) : (
              <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
                {history.map((nums, idx) => (
                  <div key={idx} style={{
                    display: 'flex',
                    alignItems: 'center',
                    gap: '8px',
                    padding: '10px 12px',
                    background: 'rgba(255,255,255,0.02)',
                    borderRadius: '8px'
                  }}>
                    <span style={{
                      color: '#64748b',
                      fontSize: '11px',
                      width: '20px'
                    }}>#{idx + 1}</span>
                    {nums.map((n, i) => (
                      <span key={i} style={{
                        width: '28px',
                        height: '28px',
                        borderRadius: '50%',
                        background: getBallColor(n).bg,
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        fontSize: '11px',
                        fontWeight: '700',
                        color: 'white'
                      }}>{n}</span>
                    ))}
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Footer */}
        <div style={{
          textAlign: 'center',
          color: '#475569',
          fontSize: '12px'
        }}>
          <p style={{ margin: 0 }}>
            ⚠️ This app is for entertainment purposes only. No winning guarantee.
          </p>
        </div>
      </div>

      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Oswald:wght@400;600;700&family=Poppins:wght@400;500;600;700&display=swap');
        
        @keyframes spin {
          to { transform: rotate(360deg); }
        }
        
        @keyframes pulse {
          0%, 100% { opacity: 1; }
          50% { opacity: 0.5; }
        }
        
        ::-webkit-scrollbar {
          width: 4px;
        }
        ::-webkit-scrollbar-track {
          background: rgba(255,255,255,0.05);
          border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb {
          background: rgba(255,255,255,0.2);
          border-radius: 4px;
        }
      `}</style>
    </div>
  );
}
