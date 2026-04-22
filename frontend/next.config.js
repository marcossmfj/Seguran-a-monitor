/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'standalone',
  // Otimização de imagens se necessário
  images: {
    unoptimized: true,
  },
}

module.exports = nextConfig
