import path from 'node:path';
import type { NextConfig } from 'next';

const nextConfig: NextConfig = {
  poweredByHeader: false,
  experimental: { cpus: 1 },

  outputFileTracingRoot: path.join(process.cwd(), '../..'),

  outputFileTracingIncludes: {
    '/*': ['../../content/**/*'],
  },
};

export default nextConfig;
