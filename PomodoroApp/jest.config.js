module.exports = {
  preset: 'react-native',
  transformIgnorePatterns: [
    'node_modules/(?!(react-native|react-native-sound)/)',
  ],
  moduleNameMapper: {
    '\\.(mp3)$': '<rootDir>/__mocks__/fileMock.js',
  },
  setupFilesAfterEnv: ['./__mocks__/soundMock.js']
};
