jest.mock('react-native-sound', () => {
  return jest.fn().mockImplementation(() => {
    return {
      play: jest.fn(),
      // Diğer metodları da buraya ekleyebilirsiniz
    };
  });
});
